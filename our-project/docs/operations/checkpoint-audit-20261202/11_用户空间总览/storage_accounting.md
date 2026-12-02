# 存储核算（storage_accounting）

## 1. 三套数字为什么不一样

| 口径 | 数值 | 计算方式 | 用途 |
|---|---:|---|---|
| `df` 已用 | 2.82 TiB | 块设备已分配块 | 整盘状态 |
| `df` 可用 | 447.6 GiB | 仅非特权用户可写部分 | 还能写多少 |
| `df` Use% | 87% | `used/(used+avail)` | 传统告警口径 |
| 真实占用率 | 82.2% | `used/total` | 物理占比 |
| `du <HOME>` | 685 GiB（23:31）→ 701.7 GiB（00:03） | 目录树块统计 | 个人空间 |

### 1.1 df 的 87% 从哪来

```
total   = 3,778,190,245,888   (3.44 TiB)
used    = 3,105,617,264,640   (2.82 TiB)
avail   =   480,574,889,984   (447.6 GiB)
reserved=   191,998,091,264   (178.8 GiB, ext4 5% 保留块)
```

`used/total = 82.2%`，`used/(used+avail) = 86.6%`（df 报 87%）。**保留块是 root 专用的 5%**，普通进程无法使用，所以实际可写空间只有 447.6 GiB。

### 1.2 du 685 → 701.7 GiB

23:31 与 00:03 两次统计差 16.7 GiB，唯一显著变化是：

```
路由/.runtime/verifier-dependencies   15.0 GiB → 31.4 GiB   (+16.4 GiB, +147k 文件)
```

这是 benchmark 运行时在写入的依赖缓存，属于活动数据，不是统计误差。

### 1.3 逻辑 756.07 GiB vs 实际 701.71 GiB

差 54.4 GiB 是**稀疏文件**，主要是：

```
ai-serving/models/MiniMax-H3/diffusion_models/minimax_h3_fl2va_bf16.safetensors
  表观 61.7 GiB，实际分配 4.8 GiB   → 空洞 56.9 GiB
```

其余文件 `st_size ≈ st_blocks*512`。逐文件 `st_blocks` 已记录在 `16_逐文件资产清单/`。

## 2. df 与 du 的整盘差额

```
df used                2.82 TiB
du <HOME>           0.69 TiB
------------------------------
差额                   2.13 TiB
```

能解释的部分：

| 项 | 约值 | 证据 |
|---|---:|---|
| 其他用户 HOME | ~1.6 TiB | `du` 报 "权限不够"；`/home` 下有 7 个他人目录 |
| `/data` | 505 GiB | `/data/vllm` 模型，root 所有 |
| `/usr` `/var` `/opt` | 44 GiB | 系统 |
| 系统 Docker（`/var/lib/docker`） | UNKNOWN | 未授权扫描 |

**剩余未归因：UNKNOWN。** 未使用 `lsof +L1`（需 root）检查已删除但仍打开的文件，因此不排除有少量该情况。

## 3. 个人空间的"可释放"边界

```
701.71 GiB  当前占用
 -196.8      Docker VM qcow2（运行中，不可直接删）
 - 82.0      ai-serving 运行所需模型（MiniMax 默认变体 52 + Drama3 22.4 + Breeze 7.2 + LoRA 0.1）
 - 30.3      运行中服务的 venv
 -  9.6      ModelRouter 基座（laya/kev/qwen）
 - 26.5      ModelRouter 计划内保留 checkpoint（A 档）
 -  3.0      代码、文档、配置、小型项目
=  353.5 GiB 不可动
```

可释放上限约 **348 GiB**（不含 Docker shrink 的 VM 内部回收）。这决定了 400/500 GiB 目标在当前架构下不可行，详见 `17_全用户空间清理预案/README.md`。

## 4. 结论

- 磁盘紧张是真的（只剩 447.6 GiB 且低于策略 20% 阈值），但不是"checkpoint 太多"造成的。
- 真正的结构性问题：**306 GiB 的 AI Serving 模型 + 197 GiB 的 Docker VM** 合计 503 GiB，占个人空间 71.7%。
- 想真正拿回 300 GiB 以上，必须动 Docker VM（停机 shrink），只删 checkpoint 最多 30 GiB。
