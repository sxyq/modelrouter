# 一致性校验（consistency_validation）

## 1. 交叉核对

| 检查 | 方法 | 结果 |
|---|---|---|
| HOME 总量 vs 一级目录求和 | `home_dirs.csv` depth-1 求和 = 701.71 GiB | 一致 |
| 权重文件 vs checkpoint 台账 | `find -name *.safetensors` 60 个 vs 台账 59（差 1 个 <1 MiB head.pt） | 已解释 |
| `ai-serving/models` 求和 | 6 个模型目录合计 269.3 GiB = 二级目录值 | 一致 |
| Docker 镜像数 | `system df` 101 = `docker images` 101 = `inspect` 99 唯一 ID | 差 2 为 tag 重复，已注明 |
| 可回收量 | Docker 报 119.5 GB，按 unique 层核对未超总大小 | 合理 |
| qcow2 实际 vs 表观 | 211,176,980,480 vs 211,178,471,424（差 1.5 MB 元数据） | 一致，非稀疏 |
| 计划释放 vs 资产表 | S1..S4 逐 unit 求和与 `storage_projection.json` 一致 | 一致 |
| Kev 候选指标 | 26 行中 20 行有 `val_acc`，与 `metrics.report.clean` 逐条对齐 | 一致 |
| benchmark 批次 | 4 个批次目录存在，`model_entities.json` 可解析 | 一致 |

## 2. 已知不一致（保留原样）

| 项 | 描述 | 处理 |
|---|---|---|
| `F05-e01` | `retention_status=PRUNED_LOW_SCORE` 但实体在、Serving 在用 | 台账标 EXISTS + 备注，不修正原文件 |
| 4 个 `P0_*` | `RETAINED_TOP_K` + `weights_saved=true` 但实体缺失 | 记 MISSING |
| V9 `updates=7313` | 三个实体同值，非增量 | 见 `audit_corrections.md` C1 |
| `verifier-dependencies` | 15 → 31.4 GiB 持续增长 | 记活动数据 |
| `.cache` 6.2 vs HF 快照 6.2 | 一致 | — |
| 镜像 101 vs 唯一 ID 99 | 同名不同 tag | 已注明 |

## 3. 数字口径

- 所有 GiB 均为 `bytes / 2^30`；GB（Docker）为十进制，两者不混用。
- 计划释放量用**实际分配**（`st_blocks*512`），不用表观大小。这是为什么 `fl2va_bf16`（表观 61.7 GiB）只记 4.8 GiB。
- 不重复累加父子目录：每个 unit 是独立资产，父目录不在 unit 列表里。

## 4. 无法校验的项

| 项 | 原因 |
|---|---|
| qcow2 内文件系统实际使用量 | 需挂载或 guest 内 `df`，VM 运行中不做 |
| Docker 层共享的精确字节 | `system df` 已给 unique/shared，但层间共享无法逐层拆分 |
| 其他用户占用 | 无读权限 |
| 已删除但仍打开的文件 | 需 root 执行 `lsof +L1` |
| 历史 checkpoint 的真实内容 | 已删，只剩元数据 |

## 5. 结论

主要数字自洽，差异项均有解释。**不把 UNKNOWN 写成 0，不把推断写成事实。**
