# Docker 存储生命周期

本轮只解决两件事：**镜像/容器用完不回收**，以及 **qcow2 只涨不缩**。模型权重、共享 Python 环境、科研数据不在范围内。

## 1 当前实测占用（2026-12-04 00:26）

| 项 | 值 |
|---|---|
| 根分区 | 3,778,190,245,888 B，已用 3,014,028,627,968 B（85%），可用 572,163,526,656 B |
| HOME | 698,358,475,367 B |
| `路由/.runtime` | 213,898,652,194 B |
| `路由/our-project` | 30,973,011,168 B |
| `路由/runs` | 13,252,197,083 B |
| `路由/models` | 10,348,874,339 B |
| `路由/data` | 8,808,733,686 B |
| `docker.qcow2` | 211,176,980,480 B（197 GiB），qcow2 虚拟容量 200 GiB |
| 客户机内 `/` | 196.0 G，已用 125.8 G，可用 61.3 G（67%） |
| Docker 镜像 | 101 → 99（本轮清掉 2 个悬空层） |
| 容器 / Volume / Build Cache | 0 / 0 / 3（24.58 kB） |
| 活动任务 | 2 个 RQ1 批次（`20261112-v9-model-only` 9h14m、`20261112-v9-joint-paired` 19m） |

镜像按来源分组：**93 个公共任务镜像**（89 个 `alexgshaw/*:20251031` + 4 个 `swerebenchv2/*`）、**6 个自建镜像**（`modelrouter-v9-global:*`、`modelrouter-v9-joint-*:20261107`）、2 个悬空层（已清）。

## 2 Docker 实例核查

| 实例 | socket | daemon | Docker Root Dir | 归属 | 处置 |
|---|---|---|---|---|---|
| QEMU 虚拟机内 Docker | `.runtime/docker-vm/docker.sock` | 29.9.2，`84d3e452-…` | `/var/lib/docker`（VM 内） | 本人项目 | 本专项对象 |
| 宿主机系统 Docker | `/var/run/docker.sock` | dockerd PID 1383596（root） | `/var/lib/docker` | 系统服务，`syy` 无 docker 组、无 sudo 免密 | 不动 |
| rootless Docker | — | 无 | 无 | — | 不存在 |

- 只有 **1 个 qcow2**、**1 个 VM**（`qemu.pid` 对应 PID 3832028，已运行 18 天），无旧 VM、无镜像备份文件。
- 跨 daemon 无重复镜像：宿主机 Docker 未运行任何本项目镜像（无权限读取，但从无法连接与项目运行方式可判定；如需确认须由 root 执行 `docker images`）。
- 同一镜像多标签不等于多副本：`modelrouter-v9-joint-hikari-py-hikari-2224` 与其 `-continued` 变体 **12 层完全相同**，只是两个 tag，物理只有一份。

## 3 旧机制为什么留镜像

调用链：`modelrouter.benchmark rq1` → `rq1_batch.run_unit` → `python -m modelrouter.benchmark resume <episode>` → `run_iteration` → `harbor run --env docker`。

Harbor 在 trial 结束时只做一件事：

```python
await self._run_docker_compose_command(["down", "--rmi", "local", "--volumes", "--remove-orphans"])
```

`--rmi local` 的语义是**只删没有自定义 tag 的镜像**。而本项目的两条路径都带 tag：

- 预构建路径 `docker-compose-prebuilt.yaml` 用 `image: ${PREBUILT_IMAGE_NAME}`，即 `alexgshaw/<task>:20251031`；
- 自建路径的镜像被显式命名（`modelrouter-v9-*`）。

所以容器每轮都被删干净（容器数长期为 0），镜像一个都不会走。项目侧也没有任何补充回收逻辑——这就是"容器 0、镜像 99"的原因。

另外 `docker system df` 报的"119.5 GB reclaimable"具有误导性：它只表示"当前没有容器在用"，而这些镜像正是尚未执行的 89 个 TB2.0 任务的运行环境，删掉就要重拉。

## 4 新机制

新增 `modelrouter/benchmark/docker_lifecycle.py`，四个部件：

**lease（引用保护）** — 每个 unit 开始前，把该 unit 声明需要的镜像写进 `.runtime/docker-lifecycle/leases/<id>.json`，含 pid 与 `/proc/<pid>/stat` 的启动时刻（防 pid 复用）。只要持有者进程活着，这些镜像永不回收。写入时持共享锁。

**queue（排队保护）** — 批次启动时把尚未完成的 unit 所声明的镜像登记到 `queued/<iter>.json`。同一 task 的多个策略/种子共用一个镜像，若只按当前 unit 加锁，下一个 unit 就得重拉几 GB。

**ownership（归属）** — unit 结束前后各取一次镜像清单，新出现的镜像归属到该 unit。这样可以精确知道"这个镜像是这次跑出来的"，不靠命名猜测。

**evidence（重建依据）** — 自建镜像在被考虑删除前，先落盘 `inspect` + `history` + Dockerfile 全文到 `evidence/`。没有重建依据的自建镜像一律 `HELD`，不删。

回收器 `collect()` 的判定顺序：容器在用 → 跳过；被 lease 或 queue 引用 → 跳过；镜像年龄小于 `--min-age`（默认 30 分钟）→ 跳过；来源未知 / 自建 → 保留；公共镜像但非本次 run 产生且未显式 `--include-public` → 保留；其余才 `docker rmi`。**全程不用 `docker system prune -a`**，只按精确 ref 删除。

并发安全：`collect` 持 `gc.lock` 排他锁，`acquire` 持共享锁，删除前在锁内重新确认镜像仍未被引用，因此不会出现"某任务刚准备用就被删掉"。任何回收异常只记 `DOCKER_GC` 事件，不阻断 benchmark。

触发点：`run_iteration` 每个 unit 结束后 `record_new` → `release` → `collect`；`rq1_batch.main` 启动时 `register_queue`。环境变量 `MODELROUTER_DOCKER_GC=off` 可整体关闭。

## 5 使用

```bash
cd /home/syy/路由
.venv/bin/python -m modelrouter.benchmark docker-status            # 按来源分组盘点
.venv/bin/python -m modelrouter.benchmark docker-gc --dry-run      # 只报告
.venv/bin/python -m modelrouter.benchmark docker-gc                # 回收本次 run 产生的空闲镜像
.venv/bin/python -m modelrouter.benchmark docker-gc --include-public   # 追加回收闲置公共任务镜像（下次运行需重拉）
.venv/bin/python -m modelrouter.benchmark docker-gc --only dangling    # 只清悬空层
```

## 6 qcow2 修复

`start.sh` 的 `-drive` 原本没有 `discard=unmap`，客户机释放的块永远不会还给宿主。

实测证据：客户机内 `fstrim -v /` 报告 `75416797184 bytes trimmed`（70.2 GiB，3.65 秒），宿主 `docker.qcow2` 前后均为 211,176,980,480 B，**一字节未减**。

修复：`start.sh` 增加 `discard=unmap,detect-zeroes=unmap`（已写入，备份在 `start.sh.nodiscard`）。参数合法性已验证：`discard=bogus` 被 QEMU 拒绝并报 `Invalid discard option`，说明解析生效。

执行脚本 `scripts/docker_maintenance.sh`，顺序与要求一致：

1. 校验无容器、无 `modelrouter.benchmark` 进程（否则拒绝，`--force` 可跳过）；
2. `docker-gc` 回收空闲镜像（默认策略，不加 `--include-public`）；
3. 客户机 `sync; poweroff` 优雅停机，180 秒未退出则 TERM/KILL；
4. 用新配置启动；
5. 300 秒内客户机未恢复 → **自动回滚**到 `start.sh.nodiscard` 并重启，退出码 4；
6. `fstrim -v /`；
7. 报告 qcow2 与 `/home` 可用空间前后值；
8. 回收不足 1 GiB 时提示离线 `qemu-img convert -O qcow2 -c` 作为兜底（不自动执行）。

`scripts/docker_maintenance_watch.sh` 负责等窗口：连续 10 分钟无容器且无 benchmark 进程才动手，12 小时仍不空闲则放弃并留日志。

预期回收：客户机已用 125.8 G，qcow2 占 197 G，差额约 **70 GiB** 是历史删除留下的僵尸块，启用 discard 后一次 TRIM 即可归还宿主。

## 7 长期约定

- 每批实验结束后立刻 `docker-gc`；结果同步到 GitHub / Google Drive 后再清服务器冗余结果。
- 只保留一个正式 qcow2；不要把 `qemu-img convert` 的中间产物留在磁盘上。
- 公共任务镜像按任务矩阵需要保留；只有确认某 task 不再进入实验矩阵时才 `--include-public` 清理。
- 自建镜像删除前必须有 `evidence/` 记录，且 `rebuildable=true`。
