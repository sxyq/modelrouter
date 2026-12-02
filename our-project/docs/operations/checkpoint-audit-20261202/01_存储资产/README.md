# 01 存储资产

## 1. 目录内容

| 文件 | 内容 |
|---|---|
| `disk_summary.json` | 文件系统、各根目录字节数、Docker 镜像层、400 GB 口径解释 |
| `directory_inventory.csv` | 一、二级目录的 logical/allocated/file_count（按体积降序） |
| `duplicate_groups.csv` | 按 sha256 判定的精确重复组 |
| `file_inventory/README.md` | 逐文件清单（431,144 行）的去向说明 |

## 2. 占用结构（2026-12-02 23:39）

```
/ (nvme0n1p2)                3.44 TiB 总 ｜ 2.82 TiB 用 ｜ 447.6 GiB 可用 ｜ 87%
└─ <PROJECT_ROOT>            334 GiB
   ├─ .runtime               213 GiB   ← 非训练资产
   │  ├─ docker-vm           197 GiB   ← qcow2，VM 正在运行
   │  └─ verifier-deps        15 GiB   ← benchmark 依赖缓存
   ├─ our-project             45.6 GiB ← 其中 results/benchmark ≈ 45 GiB / 42.9 万小文件
   ├─ runs                    39.5 GiB ← 训练 Run 与 checkpoint
   ├─ data                    23.3 GiB ← 公开数据，可重下载
   ├─ models                   9.6 GiB ← 基座与原始 Adapter
   └─ external                 1.3 GiB
```

## 3. Checkpoint 体积分布

| 家族 | 实体数 | 体积 GiB |
|---|---:|---:|
| laya（含 V8/V9 步骤与核心池） | 15 | 18.05 |
| v9_laya（GLM/HY4 合并导出） | 13 | 10.20 |
| kev（V8 Adapter） | 11 | 1.26 |
| v9_kev | 3 | 0.38 |
| shared_base（Qwen3.5-4B） | 1 | 8.68 |
| **合计** | **43** | **38.57** |

单个 Laya epoch 约 803.6 MiB；含 `optim_state.pt` 的恢复点约 4 GiB；Kev Adapter 约 128.9 MiB。

## 4. Docker 镜像层

```
Docker Images   101 个   134.7 GB   其中 119.5 GB (88%) 可回收
Containers        0 个     0 B
Volumes           0 个     0 B
```

镜像主要是 Terminal-Bench 任务环境（`alexgshaw/*`、`swerebenchv2/*`、`modelrouter-v9-*`）。
**本轮禁止 Docker 清理**，且 VM 自 2026-11-15 起持续运行（qemu PID 3832028），删除 qcow2 会直接破坏 benchmark 环境。

## 5. 为什么不是 400 GB

| 口径 | 数值 |
|---|---:|
| 全部 checkpoint 实体 | 38.57 GiB |
| runs + models + data + our-project | 118.0 GiB |
| 路由全部内容（含 .runtime） | 334 GiB |
| 路由 + Project-Code-Generation + bridge/jinghe | ≈ 358 GiB |

任何单一边界都到不了 400 GiB。最合理的解释是**历史快照**：`router_data/top5_core_checkpoint_manifest.json`（2026-10-13）已记录一次 **95.74 GiB** 的物理清理，清理前实体更多；用户记忆中的 400 GB 应早于那次清理，或把 Docker 镜像层一并计入了。

## 6. 重复与共享

- 唯一精确重复：`V9-K3-GLM-LAYA-20261111` 与 `.../checkpoint_latest`，sha256 相同，842,609,220 B。
- 未见硬链接（`nlink` 均为 1），未见跨目录共享权重。
- `best`/`checkpoint_latest` 中只有前者是软链（`F05/checkpoints/best -> epoch_01`），后者是实体副本——这正是重复的来源。
