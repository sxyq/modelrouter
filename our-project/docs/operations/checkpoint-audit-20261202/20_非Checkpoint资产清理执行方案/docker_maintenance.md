# Docker VM 维护方案（停机回收宿主机空间）

> **本轮不执行。** 需要单独停机窗口与用户确认。
> 关键前提：qemu 当前启动参数**没有 `discard=unmap`**，因此在 VM 内删除镜像，宿主机**不会释放任何字节**。

## 1. 现状

| 项 | 值 |
|---|---|
| qcow2 路径 | `.runtime/docker-vm/docker.qcow2` |
| 表观大小 / 实占 | 200 GiB / 196.8 GiB（**非稀疏**） |
| 快照 | 无 |
| 镜像 / 容器 / 卷 | 99（含 2 悬空）/ 0 / 0 |
| 镜像占用 | 134.7 GB，其中 **119.5 GB 可回收**（88%） |
| 构建缓存 | 24.58 kB |
| 启动方式 | `start.sh` → `qemu-system-x86_64 -drive file=...,if=virtio,format=qcow2` |
| 宿主端口 | `127.0.0.1:12222 -> 22`，docker socket 挂到 `.runtime/docker-vm/docker.sock` |

镜像分类（详见 `docker_images.csv`）：

- **89 个 `alexgshaw/*:20251031`**：terminal-bench 公共任务镜像，可从 Docker Hub 按 digest 重拉 → 删除候选；
- **4 个 `swerebenchv2/*`**：固定上游 commit（`650-4827c1a` 等），joint 批次依赖 → 保留；
- **6 个 `modelrouter-v9-*`**：buildah 1.38.1 自建，仓库内**没有 Dockerfile**，重建依据不全 → 保留；
- 2 个悬空镜像 `<none>` → 删除。

## 2. 为什么不能只 `docker rmi`

qcow2 里的块一旦分配就不会自动归还。VM 内删 119.5 GB 后：

- `docker system df` 会显示空间已释放；
- 宿主机 `df` **不变**；
- `qemu-img info` 的 disk size 仍接近 197 GiB。

必须做 **discard + convert** 两步。

## 3. 执行步骤

### 3.1 前置检查（不停机）

```bash
# 1) 确认没有 benchmark 在跑/排队
pgrep -af "controller|terminal-bench|harbor" | grep -v grep
docker ps -a            # 必须为空

# 2) 记录基线
df -B1 / | tail -1
ls -l --block-size=1 .runtime/docker-vm/docker.qcow2
docker system df

# 3) 保存镜像清单与 digest（已存于 20_/docker_images.csv）
docker images --no-trunc --format '{{.Repository}}|{{.Tag}}|{{.ID}}|{{.Size}}' > /tmp/docker_images_before.txt
```

### 3.2 VM 内删除公共镜像（不停机）

```bash
export DOCKER_HOST=unix://$PWD/.runtime/docker-vm/docker.sock

# 仅删 alexgshaw 前缀，逐个显式列出，不用 prune -a（会误删保留镜像）
docker images --format '{{.Repository}}:{{.Tag}}' | grep '^alexgshaw/' > /tmp/to_remove.txt
wc -l /tmp/to_remove.txt      # 期望 89
xargs -a /tmp/to_remove.txt -r docker rmi

# 悬空镜像
docker image prune -f

docker system df              # 期望 Images 从 134.7GB 降到 ~15GB
```

此步**不影响**宿主机空间，但会让后续 convert 变小。

### 3.3 启用 discard 并 trim（停机窗口，方案 A，推荐）

```bash
# 备份启动脚本
cp .runtime/docker-vm/start.sh .runtime/docker-vm/start.sh.bak-20261203

# 在 -drive 行追加 discard=unmap
#   -drive file=...,if=virtio,format=qcow2,discard=unmap
sed -i 's#format=qcow2#format=qcow2,discard=unmap#' .runtime/docker-vm/start.sh
grep -n "discard=unmap" .runtime/docker-vm/start.sh

# 正常关机（优先 guest 内 poweroff，避免文件系统脏）
ssh -i .runtime/docker-vm/guest_ed25519 -p 12222 root@127.0.0.1 'sync; poweroff' || kill -TERM $(cat .runtime/docker-vm/qemu.pid)
# 等待进程退出
while kill -0 $(cat .runtime/docker-vm/qemu.pid) 2>/dev/null; do sleep 2; done

# 重新启动（带 discard）
bash .runtime/docker-vm/start.sh &
sleep 20

# guest 内 fstrim：把已删除块的 TRIM 传给 qcow2
ssh -i .runtime/docker-vm/guest_ed25519 -p 12222 root@127.0.0.1 'fstrim -av; df -h /'

# 关机
ssh -i .runtime/docker-vm/guest_ed25519 -p 12222 root@127.0.0.1 'sync; poweroff'
```

### 3.4 压缩镜像文件

```bash
Q=.runtime/docker-vm/qemu/usr/bin/qemu-img
LD_LIBRARY_PATH=.runtime/docker-vm/qemu/usr/lib/x86_64-linux-gnu:.runtime/docker-vm/qemu/usr/lib \
  $Q convert -p -O qcow2 .runtime/docker-vm/docker.qcow2 .runtime/docker-vm/docker.new.qcow2

LD_LIBRARY_PATH=... $Q check .runtime/docker-vm/docker.new.qcow2
ls -l --block-size=1 .runtime/docker-vm/docker.new.qcow2   # 期望 25–40 GiB

# 保留原文件作为回滚，直到验证通过
mv .runtime/docker-vm/docker.qcow2 .runtime/docker-vm/docker.qcow2.bak-20261203
mv .runtime/docker-vm/docker.new.qcow2 .runtime/docker-vm/docker.qcow2
```

**临时空间**：`convert` 需要与产物等量的空闲（约 40 GiB）。当前 `/` 可用 447 GiB，充足。若不足，先做 E1–E4 释放。

### 3.5 验证

```bash
bash .runtime/docker-vm/start.sh &
sleep 25
export DOCKER_HOST=unix://$PWD/.runtime/docker-vm/docker.sock
docker version && docker images | head
docker run --rm hello-world          # 冒烟
ssh -i .runtime/docker-vm/guest_ed25519 -p 12222 root@127.0.0.1 'df -h /; docker ps'
df -B1 / | tail -1                   # 对比基线
```

### 3.6 回滚

```bash
kill -TERM $(cat .runtime/docker-vm/qemu.pid); sleep 5
mv .runtime/docker-vm/docker.qcow2.bak-20261203 .runtime/docker-vm/docker.qcow2
cp .runtime/docker-vm/start.sh.bak-20261203 .runtime/docker-vm/start.sh
bash .runtime/docker-vm/start.sh &
```

原 qcow2 保留到确认无误后再删（可再释放 197 GiB 的冗余副本，但**必须先确认新镜像可长期运行**，建议保留 7 天）。

## 4. 收益

| 阶段 | 宿主释放 |
|---|---|
| 仅 `docker rmi` | 0 |
| + discard/fstrim + convert | **约 100–140 GiB**（取决于删除后 VM 内实际占用，需停机后 `qemu-img info` 复测） |
| 删除 `.bak` | 再 +（新镜像大小），不建议立即做 |

## 5. 风险

| 风险 | 等级 | 缓解 |
|---|---|---|
| convert 中断导致镜像损坏 | 中 | 始终保留原文件，`qemu-img check` 通过才替换 |
| discard 参数写错导致 VM 无法启动 | 中 | 备份 `start.sh`，一条 sed 可回滚 |
| 删除镜像后 benchmark 需要重拉，拉取失败 | 中 | 89 个镜像 digest 已记录；`docker pull <repo>@<digest>` 可精确恢复 |
| 自建镜像被误删 | 高 | 白名单只匹配 `^alexgshaw/`，不使用 `prune -a` |
| 停机期间 Serving / 训练受影响 | 高 | docker socket 仅服务 benchmark；停机窗口需与训练队列协调 |
