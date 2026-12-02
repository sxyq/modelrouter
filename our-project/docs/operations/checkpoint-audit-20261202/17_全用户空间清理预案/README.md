> **⚠️ 本目录的 S2/S3/S4 已被 2026-12-03 的方向纠正部分作废。**
> ai-serving 模型（Krea-2、TripoSG、MiniMax-H3 备选变体、Drama3）不得删除。
> 最新方案与逐项决策见 `../19_清理方向纠正与最终Checkpoint精简/`。
> 本文件保留作为历史记录，不得作为执行依据。

# 17 全用户空间清理预案

> 四档方案，逐资产可追溯。所有数字为**实际分配字节**（`st_blocks*512`），不含表观大小虚高。

## 1. 四档总量

| 方案 | 释放 GiB | 执行后 HOME | 需要停机 | 主要动作 |
|---|---:|---:|---|---|
| S1 低风险 | **13.36** | 688.35 | 否 | 回收站、缓存、demo 临时、重复副本、smoke/test |
| S2 积极 | **94.47** | 607.24 | 否 | + Krea-2、TripoSG、verifier 缓存、两个 venv |
| S3 深度 | **296.63** | 405.08 | 否 | + MiniMax-H3 备选变体 123 GiB、benchmark 产物 46、公开数据 23、checkpoint 中间态 12 |
| S4 极限 | **471.39** | 230.32 | **是** | + Docker 镜像 111.3（VM 内）、Drama3 22.4、PCG 14.6、bridge 7 |

## 2. 逐级构成

### S1（13.36 GiB）
| 资产 | GiB | 依据 |
|---|---:|---|
| `.Trash` | 1.2 | 30 天前内容，无引用 |
| `.cache` | 7.0 | HF/pip 可重下载 |
| `ai-serving/tmp` | 4.1 | seedvr demo，非服务路径 |
| 重复 checkpoint 副本 | 0.78 | sha256 相同 |
| Kev smoke/test Adapter | 0.25 | 非正式产物 |

### S2（94.47 GiB，累计）
| 增量资产 | GiB | 依据 |
|---|---:|---|
| Krea-2 | 33.4 | services/configs 零命中 |
| TripoSG | 7.4 | 无服务入口 |
| verifier 依赖缓存 | 31.4 | 可重建（重建需重跑 download 脚本） |
| codellama `.venv` | 7.5 | requirements 齐全 |
| PCG `.venv` + 小型 env | 1.4 | 可重建 |

### S3（296.63 GiB，累计）
| 增量资产 | GiB | 依据 |
|---|---:|---|
| MiniMax-H3 bf16 文本编码器 | 48.0 | 默认用 int8 |
| MiniMax-H3 fl2va int8 | 31.7 | 变体未启用 |
| MiniMax-H3 fl2va pruned int8 | 19.5 | 变体未启用 |
| MiniMax-H3 nvfp4 文本编码器 | 14.6 | 未使用 |
| MiniMax-H3 w4a8 9b | 6.8 | 未使用 |
| MiniMax-H3 vae int8 | 2.6 | 用 fp16 |
| benchmark 产物 | 46.3 | **必须先归档** |
| 公开数据集 | 23.3 | 可重下载 |
| 历史 checkpoint（A 档） | 12.02 | 见 05 号目录 |

### S4（471.39 GiB，累计）
| 增量资产 | GiB | 依据 |
|---|---:|---|
| Docker 镜像 | 111.3 | **VM 内释放**，宿主需 shrink |
| Drama3 模型 | 22.4 | 服务在运行 |
| PCG 实验结果 | 14.6 | 历史项目 |
| bridge + jinghe | 7.0 | 项目状态未知 |

## 3. 100–500 GiB 可行性

| 目标 | 可行 | 实际可达 | 触发层级 | 说明 |
|---:|---|---:|---|---|
| 100 GiB | ✅ | 142.47 | S3 | 需动 MiniMax-H3 备选变体 |
| 200 GiB | ✅ | 220.45 | S3 | 同上，剩 76 GiB 余量 |
| 300 GiB | ⚠️ | 407.93 | S4 | S3 全量只有 296.63，差 3.4；补足必须动 Docker |
| 400 GiB | ⚠️ | 407.93 | S4 | 需 Docker shrink 成功 |
| 500 GiB | ❌ | 407.93 | — | 不可行，见下 |

### 为什么 500 GiB 不可行

```
701.71  HOME 总占用
-196.8  qcow2（运行中，路径 C 重构除外）
- 82.0  ai-serving 运行所需模型
- 30.3  运行中服务的 venv
-  9.6  ModelRouter 基座
- 26.5  计划内保留 checkpoint
-  3.0  代码/文档/配置
= 353.5 GiB 不可动
=> 理论上限 348 GiB
```

即使把 Drama3、PCG、bridge 全部删掉（+44 GiB），上限也只有 392 GiB；**500 GiB 只有在丢弃 Docker VM（路径 C，重构宿主 Docker）时才可能**，那属于架构变更，不是清理。

## 4. 依赖与不可逆性

| 动作 | 不可逆性 | 恢复成本 |
|---|---|---|
| 删 Krea-2 / TripoSG | 可逆（重下） | 下载 40 GiB，约 1–2 小时 |
| 删 H3 备选变体 | **半可逆**：bf16 原版可重下，int8/nvfp4 需重新量化 | 单卡 A6000 约 2–4 小时/变体 |
| 删 benchmark 产物 | **不可逆** | 重跑 3,500+ trials，数十小时 + API 费用 |
| 删 Docker 镜像 | 可逆 | 重新 pull 134 GB，网络 12.8 Mbps 下约 24 小时 |
| 删 checkpoint | **不可逆** | 重训，单 Run 1.5–40 小时 |
| VM shrink | 可逆（有备份） | 停机 20–30 分钟 |

## 5. 执行顺序建议

1. **S1 立即做**（13 GiB，零风险）
2. 确认 Krea-2 / TripoSG 无隐藏用途 → **S2**（94 GiB）
3. 先归档 benchmark 产物，再评估 **S3**（296 GiB）
4. **S4 必须单独决策**：它同时包含停机、不可逆证据删除和架构取舍

## 6. 相关文件

- `plan_S1_low_risk.csv` / `plan_S2_aggressive.csv` / `plan_S3_deep_cleanup.csv` / `plan_S4_minimal.csv`
- `protected_assets.csv`（13 项必须保留）
- `hold_for_review.csv`（4 项待定）
- `storage_projection.json`
- `target_100_200_300_400_500GiB.json`
- `execution_prerequisites.md`
