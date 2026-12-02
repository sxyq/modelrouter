# qcow2 存储分析与回收路径

## 1. 实测元数据

`qemu-img info -U`（VM 运行中只读打开）：

```
file format: qcow2
virtual size: 200 GiB (214,748,364,800 bytes)
disk size:    197 GiB (211,176,980,480 bytes)
cluster_size: 65,536
compat: 1.1
compression type: zlib
lazy refcounts: false
corrupt: false
Snapshot list: 空（无快照）
```

宿主侧：

```
ls -l  211,176,980,480   (197 GiB)
du -B1 211,178,471,424   (197 GiB，含元数据)
apparent 211,176,980,480
```

**结论：不是稀疏文件，197 / 200 GiB = 98.5% 已分配，没有任何空洞可回收。**

## 2. 关键约束：没有 discard

qemu 启动参数（PID 3832028）：

```
-drive file=...docker.qcow2,if=virtio,format=qcow2
```

**没有 `discard=unmap`**。这意味着：

- 在 VM 里删文件 / `fstrim`，只是 guest 文件系统释放块；
- qcow2 文件**不会缩小**，宿主 `df` 不会有任何变化；
- 所以在 VM 内删掉 100 GiB 镜像，宿主可用空间仍然是 447.6 GiB。

这是"VM 内释放 ≠ 宿主释放"的根因。

## 3. VM 内部可回收量

Docker API（`unix://.../docker-vm/docker.sock`）：

| 项 | 数值 |
|---|---:|
| 镜像 | 101 个，134.7 GB |
| 可回收 | 119.5 GB（88%） |
| 容器 | 0 |
| Volume | 0 |
| Build Cache | 3 条 / 24.58 kB |

镜像分三族：

| 族 | 数量级 | 用途 | 可重建 |
|---|---|---|---|
| `alexgshaw/*`（Terminal-Bench 任务环境） | 80+ | benchmark 沙箱 | 可从 registry 拉取或 Dockerfile 重建 |
| `swerebenchv2/*` | 4 | SWE-bench 环境 | 可重建 |
| `modelrouter-v9-*` | 8 | 自建训练/评测镜像 | 有 Dockerfile 可重建 |

共享层很多（如 `alexgshaw/*` 共享 117.3 MB 基础层，`swerebenchv2/*` 共享 1.8–4.7 GB），**不能把各镜像 SIZE 直接相加当作可回收**。Docker 的 `119.5 GB reclaimable` 已按 unique 层计算。

## 4. 三条回收路径（按侵入性排序）

### 路径 A：重开 discard（推荐，但需重启 VM 一次）

1. 停 VM（`qemu` 进程 3832028，需先停 docker 服务与容器——当前容器为 0，风险低）
2. 修改启动参数，加 `discard=unmap`
3. 启动后在 guest 内 `fstrim -av`
4. qcow2 会随 guest 释放逐块缩小

预期：删完 119.5 GB 镜像 + trim 后，qcow2 从 197 GiB 降到 **约 80–90 GiB**，宿主释放 **约 105–115 GiB**。
风险：中。需要一次完整的 VM 停机与验证（benchmark 环境不可用约 5–10 分钟）。

### 路径 B：停机 + `qemu-img convert`（彻底，但吃临时空间）

1. 停机
2. `qemu-img convert -O qcow2 -c docker.qcow2 docker.new.qcow2`
3. 校验后替换

预期：压缩后约 80–95 GiB，宿主释放约 100–115 GiB。
代价：需要至少 **90 GiB 临时空间**（当前 447.6 GiB，够），转换 200 GiB 约 10–20 分钟。
风险：中高。转换期间断电 = 数据损坏；必须先备份元数据并校验 `qemu-img check`。

### 路径 C：丢弃 VM，改为宿主机 Docker（重构）

把 benchmark 沙箱迁到宿主 Docker（系统已有 `/var/lib/docker`），彻底删除 qcow2。
收益最大（197 GiB 全回收），但需要重建全部镜像、改 `docker_host` 配置、重跑验证，工作量以天计。
**不建议在本轮或下一轮做。**

## 5. 数据完整性

- `qemu-img check` 因镜像被占用未执行（`-U` 只读打开可查 info，check 需要更严格锁）。
- 无快照，无 backing file（`Child node '/file'` 即自身），因此不存在链式依赖。
- 当前 `corrupt: false`。

## 6. 停机需求与风险汇总

| 项 | 路径 A | 路径 B |
|---|---|---|
| 需要停机 | 是（约 5–10 min） | 是（约 20–30 min） |
| 需要临时空间 | 否 | 是，约 90 GiB |
| 宿主可释放 | 105–115 GiB | 100–115 GiB |
| 失败后果 | VM 起不来（可回滚启动参数） | qcow2 损坏（需备份） |
| 对 benchmark 影响 | 中断一次 | 中断一次 |

## 7. 结论

- 不重启 VM，Docker 里删多少都不会让宿主多出 1 字节。
- 想拿回 100 GiB 量级，**必须走路径 A 或 B**，且要先确认当前没有 benchmark 任务在跑（当前容器数 0，是窗口期）。
- 本轮不执行任何 VM 操作，只记录方案。
