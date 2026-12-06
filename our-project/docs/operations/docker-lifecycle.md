# Docker 存储生命周期

本轮只解决两件事：**镜像/容器用完不回收**，以及 **qcow2 只涨不缩**。模型权重、共享 Python 环境、科研数据不在范围内。

## 1 当前实测占用（2026-12-04 03:36）

| 项 | 值 |
|---|---|
| 根分区 | 3,778,190,245,888 B，已用 3,014,668,132,352 B（85%），可用 571,524,022,272 B |
| HOME（`du -s -B1`，实占） | 640,313,831,424 B（清理 1.67 GB 临时导出后 638,722,285,568 B） |
| HOME（`du -sb`，表观） | 698,982,541,141 B |
| `路由/.runtime` | 214,129,274,880 B |
| `路由/our-project` | 31,900,418,048 B |
| `路由/runs` | 13,259,632,640 B |
| `路由/models` | 10,349,268,992 B |
| `路由/data` | 8,809,684,992 B |
| `docker.qcow2` 逻辑大小 | 211,176,980,480 B |
| `docker.qcow2` 分配块 | 211,178,471,424 B（`stat -c %b × %B`，与 `du` 一致） |
| 客户机内 `/` | 210,467,737,600 B，已用 135,437,869,056 B，可用 65,367,191,552 B（67%） |
| Docker 镜像 | 99 个 tag / 99 个唯一 ID |
| 容器 / Volume / Build Cache | 2 个运行中 / 0 / 3（24.58 kB） |

镜像按来源分组：**93 个公共任务镜像**（89 个 `alexgshaw/*:20251031` + 4 个 `swerebenchv2/*`）、**6 个自建镜像**（`modelrouter-v9-global:*`、`modelrouter-v9-joint-*`）。

按唯一 rootfs 层计算：公共镜像 **81.2 GiB**，自建镜像 **7.7 GiB**。同一镜像的多个 tag 共享层只计一次，不按 tag 数量重复计算。

## 2 Docker 实例核查

| 实例 | socket | daemon | Docker Root Dir | 归属 | 处置 |
|---|---|---|---|---|---|
| QEMU 虚拟机内 Docker | `.runtime/docker-vm/docker.sock` | 29.9.2，`84d3e452-…` | `/var/lib/docker`（VM 内） | 本人项目 | 本专项对象 |
| 宿主机系统 Docker | `/var/run/docker.sock` | dockerd PID 1383596（root） | `/var/lib/docker` | 系统服务，`syy` 无 docker 组、无 sudo 免密 | 不动 |
| rootless Docker | — | 无 | 无 | — | 不存在 |

- 只有 **1 个 qcow2**、**1 个 VM**，无旧 VM、无镜像备份文件。
- 同一镜像多标签不等于多副本：`modelrouter-v9-joint-hikari-py-hikari-2224` 与其 `-continued` 变体 12 层完全相同，只是两个 tag，物理只有一份。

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

`docker system df` 报的"119.1 GB reclaimable"只表示"当前没有容器在用"，并不等于可以安全删除；新回收器按引用、来源和远端摘要逐项判断。

## 4 新机制

新增 `modelrouter/benchmark/docker_lifecycle.py`，核心部件：

**lease（引用保护）** — 每个 unit 开始前，把该 unit 声明需要的镜像写进 `.runtime/docker-lifecycle/leases/<id>.json`，含 pid 与 `/proc/<pid>/stat` 的启动时刻（防 pid 复用）。**存活进程的 lease 不设墙钟有效期**：跑 24 小时以上的 Benchmark 仍持有保护；只有记录本身没有可用 pid 时才用 24 小时兜底 TTL。

**queue（排队保护）** — 批次启动和每个 unit 结束时，把尚未完成的 unit 所声明的镜像登记到 `queued/<iter>.json`。注册、更新、回收全部使用同一把 `gc.lock`；进程存活即保护，不因 12 小时过期。

**ownership（归属）** — unit 结束前后各取一次镜像清单，新出现的镜像归属到该 unit，并记录 `task_id`/`task_source`，供重建依据判断。

**evidence（重建依据）** — 自建镜像在被考虑删除前，先落盘 `inspect` + `history` + Dockerfile 全文到 `evidence/`。`rebuildable` 只认磁盘上的 Dockerfile 或任务定义中声明的镜像，**不把 history 当日志当重建配方**。

**回收器 `collect()`** 的判定顺序：

1. Docker 不可查询或 `docker images`/`docker ps` 失败 → **立即中止，不删任何东西**（绝不把失败当成 0 个容器）；
2. 容器在用、被 lease/queue 引用 → 跳过；
3. 镜像年龄小于 `--min-age`（默认 30 分钟）→ 跳过；
4. 来源未知 → 保留；
5. 公共镜像：**必须等整批 Benchmark 结束且队列为空**（`host_idle`），且每个 tag 的 `Docker-Content-Digest` 与本地 `RepoDigests` 真实匹配，才删除；
6. 自建镜像：`rebuildable=true` 才删；不能精确重建的默认 `HELD`，可用 `--archive-dir` 先做**校验过的** `docker save`（tar 内 config 的 SHA-256 必须等于 image id）再删；
7. 删除时同一 image id 的所有 tag 一次性删除，不单独删 tag，不破坏任务引用；容量按唯一 rootfs 层累计，共享层只算一次。

**并发安全**：`collect` 持 `gc.lock` 排他锁；`acquire`、`register_queue` 持共享锁。维护另用 `maintenance.lock` 防止维护任务重叠，GC 子进程独立持有 `gc.lock`；GC 结束后读回 lease/queue，再取得 `gc.lock`、复查容器与 benchmark，直到 VM 恢复后释放。等待中的 benchmark 进程会在复查时取消维护，新任务在 VM 恢复前不能取得 lease。

触发点：`run_iteration` 每个 unit 结束后 `record_new` → `release` → `collect`；`rq1_batch.main` 与 `run_iteration` 启动时 `register_queue`。环境变量 `MODELROUTER_DOCKER_GC=off` 可整体关闭。

## 5 远端摘要核验

`RepoDigests` 非空只说明"曾经从仓库拉过"，不能证明 tag 现在仍可获取。新实现同时检查：

- 本地 `RepoDigests` 中的 `sha256:…`；
- 注册表 HTTP `HEAD /v2/<repo>/manifests/<tag>` 返回的 `Docker-Content-Digest`；
- 两者交集非空才算 `remote_verified`。

Docker Hub 的 HTTP 检查约 1 秒/镜像；`docker manifest inspect --verbose` 在本机经代理需要 39–61 秒，只作为非 Docker Hub 的兜底。直连 `registry-1.docker.io` 在本机解析到 `::1`，因此自动回退到 `127.0.0.1:7890` 代理（可用 `MODELROUTER_REGISTRY_PROXY` 覆盖）。核验失败一律视为"不可重新获取"，保留镜像。

2026-12-04 实测：93 个公共 tag 全部与远端摘要匹配（耗时 192 秒）。但**摘要可达不等于守护进程能拉取**：本机 DNS 把 `registry-1.docker.io` 解析到 `127.0.0.1`/`::1`，VM 内没有镜像站或代理，`docker pull hello-world:latest` 直接返回 `EOF`。因此回收器在删除公共镜像前还会执行一次真实拉取探测（`pull_probe`）；探测失败时 `pull=unavailable`，所有公共镜像保持 `HELD`，不会为了腾空间而让下一批实验无法启动。拉取通路恢复后，下一次空闲窗口会自动按摘要匹配结果回收，无需改代码。

## 6 使用

```bash
cd /home/syy/路由
.venv/bin/python -m modelrouter.benchmark docker-status            # 按来源分组盘点
.venv/bin/python -m modelrouter.benchmark docker-gc --dry-run      # 只报告，不删除
.venv/bin/python -m modelrouter.benchmark docker-gc                # 批次空闲时回收公共+可重建镜像
.venv/bin/python -m modelrouter.benchmark docker-gc --no-public    # 保留公共镜像
.venv/bin/python -m modelrouter.benchmark docker-gc --only dangling # 只清悬空层
.venv/bin/python -m modelrouter.benchmark docker-verify            # 校验 lease/queue 镜像仍存在
```

`docker-gc` 在 Docker 查询失败时返回 2，调用方必须中止后续维护。

## 7 qcow2 修复

`start.sh` 的 `-drive` 原本没有 `discard=unmap`，客户机释放的块永远不会还给宿主。

实测证据：客户机内 `fstrim -v /` 报告 `75,416,797,184 bytes trimmed`（70.2 GiB），宿主 `docker.qcow2` 前后均为 211,176,980,480 B，**一字节未减**。

修复：`start.sh` 增加 `discard=unmap,detect-zeroes=unmap`（已写入，备份在 `start.sh.nodiscard`）。参数合法性已验证：`discard=bogus` 被 QEMU 拒绝并报 `Invalid discard option`，说明解析生效。

`scripts/docker_maintenance.sh` 的顺序与安全约束：

1. 以 `maintenance.lock` 独占维护流程，等待最长 60 秒；Docker `info` 与 `ps` 单次最长 60 秒；失败退出 6；
2. 初次确认无运行容器及 `modelrouter.benchmark` 进程；忙则退出 3；维护父进程不持有 `gc.lock`；
3. `docker-gc` 子进程自行取得 `gc.lock`，最多等待 60 秒；结束后读回 lease、queue 与受保护镜像，再取得 `gc.lock` 并复查活动容器和 benchmark，任何新增任务都退出 3；
4. 释放锁文件描述符后再启动可能常驻的 QEMU 子进程；`sync; poweroff` 优雅停机，180 秒未退出 → 取消并保留原 VM（退出 5），不向原 QEMU 发信号；
5. 用 `discard=unmap,detect-zeroes=unmap` 启动；300 秒内客户机未恢复则回滚到 `start.sh.nodiscard`，只对新启动失败的 QEMU 发 TERM；仍未退出则人工处理（退出 4）；
6. `fstrim -v /`，记录逻辑大小、分配块、`du`、宿主可用空间前后值；
7. 释放 `gc.lock` 后执行 `docker-verify`，失败退出 7；维护失败不会写 `.done`；
8. 回收不足 1 GiB 才提示离线 `qemu-img convert -O qcow2 -c`，不自动执行。

`--force` 已移除，脚本明确拒绝该参数。`--trim-only` 只做 GC + fstrim，不重启 VM，供 discard 已启用后的每批收尾使用。

`scripts/docker_maintenance_watch.sh` 负责等窗口：

- 连续 10 分钟无容器且无 benchmark 进程才动手；
- Docker 查询失败视为"忙"，绝不当成 0 容器；
- discard 未启用时做完整维护，已启用时只做 trim-only（默认 1 小时内不重复）；
- **只有维护退出 0 才写 `.done`**；退出 4/5/6/7 写 `.failed` 并停止看护，避免反复尝试危险动作；
- 活跃批次不会因运行时长被放弃（每次观测到活动都会重置计时）；只有连续 72 小时无法正常查询/持续异常才放弃并留日志。

当前读取（2026-12-06 14:33 台北）：Docker 客户机有 2 个 `train-fasttext` 容器运行，根文件系统已用 137,221,459,968 B；宿主 qcow2 分配 211,179,126,784 B、逻辑长度 211,177,635,840 B。活动容器期间不执行 GC、TRIM、关机或重启；本轮宿主回收量未知。历史 `fstrim` 的 75,416,797,184 B 是客户机报告值，不是宿主实收值；不得将其当作当前可回收量。镜像 `reclaimable` 只代表 Docker 报告的客户机层，不能代替宿主 qcow2 实际缩减值。

## 8 HOME 容量对照

前次 647,188,353,024 B 与当前 698,358,475,367 B 不是同一口径：

| 口径 | 前次 | 当前（03:17） | 变化 |
|---|---:|---:|---:|
| `du -s -B1`（分配块，实际占用） | 647,188,353,024 | 640,313,831,424 | **-6,874,521,600** |
| `du -sb`（表观大小） | — | 698,982,541,141 | — |

表观与实占相差 **58,668,709,717 B**，其中 **61,094,799,816 B** 来自一个稀疏文件：

```
66,280,487,368 B  logical   /home/syy/ai-serving/models/MiniMax-H3/diffusion_models/minimax_h3_fl2va_bf16.safetensors
 5,185,687,552 B  allocated
```

其余目录的表观/实占差为负（小文件块对齐），抵消了约 2.4 GB。因此：

- "HOME 又达到 698 GB"是 `du -sb` 把 66.28 GB 的稀疏模型按逻辑长度计入，**不是真实新增占用**；
- 按实际分配块，HOME 反而比前次少 6.87 GB；迁出 16.9 GB PCG 历史数据后，新增写入约 10.0 GB；
- 新增主要来自 ai-serving 模型文件（Krea-2 26.28 GB、MiniMax int8 20.98 GB、qwen3vl 8.88 GB 等，属保护范围）和 pip 缓存（5.97 GB，另一会话仍在使用，未清理）；
- Benchmark 结果 `our-project/results` 30.76 GB，Verifier 依赖缓存 380 MB，服务器上没有 `.git`/LFS 对象；
- 已清理 6 个 11 月的 `rq1-watch-export.*`/`rq1-history-*` 临时导出（源结果均存在，无缺失文件）和 `/tmp/ct_src.bin`，共释放 **1,666,371,584 B**；
- 保留 `20261108-v9-rq1-glm/.private.tar.zst`（1.17 GB）：其解包目录已不存在，是 193,823 个私有文件的唯一副本，属未外部归档的科研原件。

## 9 固定保护范围

以下对象不在回收范围，任何脚本都不得触碰：

- `ai-serving` 全部模型（含上述稀疏文件）；
- 所有共享 Python 环境（`.runtime/benchmark-venv`、`ai-serving/env`、各项目 venv）；
- ModelRouter 保留的 12 个模型实体；
- 正在运行及仍需续跑的实验（lease/queue 保护）；
- 尚未外部归档的科研原件；
- 宿主机系统 Docker 及其他用户资产。

## 10 长期约定

- 每批实验结束后由看护进程自动 `docker-gc` + `fstrim`；结果同步到 GitHub / Google Drive 后再清服务器冗余结果。
- 只保留一个正式 qcow2；不要把 `qemu-img convert` 的中间产物留在磁盘上。
- 公共镜像默认在批次空闲且远端摘要匹配后自动回收；如需保留某批环境，用 `--no-public` 或临时 `MODELROUTER_DOCKER_GC=off`。
- 自建镜像删除前必须有 `evidence/` 记录；不能精确重建的必须先做校验过的 `docker save` 归档，否则保持 `HELD`。
