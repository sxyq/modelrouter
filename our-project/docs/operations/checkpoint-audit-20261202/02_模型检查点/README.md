# 02 模型检查点台账

## 1. 覆盖

| 家族 | 实体 | 说明 |
|---|---:|---|
| `laya` | 15 | Laya-421M 原始模型、F05/F11/F12/F13/F14/F15、P0 旧核心池、V9 步骤链、R1/R2 课程父权重 |
| `v9_laya` | 13 | `V9_LAYA_001`、`STEP_002/003/004/006/007/008/009/010`、`V9-K3-*` 合并导出 |
| `kev` | 11 | 原始 Adapter、C03/C04/C09、R01/R11/R12、V9-001、smoke/test |
| `v9_kev` | 3 | `V9-K3-KEV-20261107`、`GLM-KEV-20261108/20261111` |
| `shared_base` | 1 | Qwen3.5-4B-Base |
| **合计** | **43** | 41 EXISTS / 1 CORRUPT / 1 DUPLICATE |

## 2. 文件

| 文件 | 内容 |
|---|---|
| `checkpoint_inventory.csv` | 43 行 × 41 字段全量台账 |
| `checkpoint_inventory/{laya,kev,v9_laya,v9_kev,shared_base}.csv` | 按家族分片，字段一致 |
| `model_lineage.json` | 每个实体的父节点 / 基座 / 阶段 |
| `historical_missing_checkpoints.csv` | 234 条历史节点（PRUNED 37 / METADATA_ONLY 146 / MISSING 4 / UNKNOWN 47） |
| `loadability_evidence.json` | 可加载性判定依据，逐项列出“为什么是 UNKNOWN” |

## 3. 关键状态说明

### 3.1 `F05-e01`：状态字段不可信

| 来源 | 值 |
|---|---|
| `run.json:history[0].retention_status` | `PRUNED_LOW_SCORE` |
| `run.json:history[0].retention_reason` | `group_top_30pct(quota=15/48, score=159.1254>=floor_153.3459); pareto_frontier_non_dominated` |
| `freed_bytes` | `0` |
| 实体 | 803.6 MiB，`loadable=true` |
| Serving | `server.log` 明确 `Loading Laya RLAgent from .../F05/checkpoints/best`，`ckpt=epoch_01` |

结论：`retention_status` 是决策标签，不代表物理删除已发生。**清理逻辑若以该字段为准，会删掉在线权重。**

### 3.2 `V9_LAYA_STEP_001-e01`：已删除，不可替代

- 删除时间：2026-11-02 11:05:32（台北）
- 原因：`outside_new_core_pool_15pct_quota(1/2)`
- 字节：846,196,996
- 现状态：`run.json` 仍保留 1 epoch / 9 次更新的训练事实，`weights_saved=false`、`loadable=false`
- 证据：`our-project/results/training/training_research.md` L157；`iterations/20261102-v9-deepseek-dev/cpu_forward_measurements.json`
- **禁止**用 `V9_LAYA_STEP_002-e01` 代表它：STEP_002 是从 F11-e01 重新跑的独立实验。

### 3.3 `KEV-V8-EXT-01/checkpoint`：不完整

目录内只有 `head.pt`（5,384,063 B），缺 `adapter_model.safetensors`。台账标 `CORRUPT`，进入 `hold_for_review.csv`。

### 3.4 `R1-e01` / `R2-e01`

实体完整（803.6 MiB），但 `run.json` 的 history 未写 `loadable` 字段，因此台账为 `UNKNOWN` 而非 `NOT_LOADABLE`。它们仍是 pruner 的默认 PINNED_PARENT，清理时必须保留。

### 3.5 V9 合并导出的 epoch 语义

`V9-K3-*` 目录下是 `model.safetensors + rl_agent_config.json + train_report.json`，没有 epoch 目录，`epoch` 字段记 `SYMLINK_OR_LATEST`，训练量以 `train_report.training.updates`（17/18）为准。

## 4. 历史缺失分布

| 状态 | 数量 | 含义 |
|---|---:|---|
| `METADATA_ONLY` | 146 | 只有 run.json 记录，从未落盘或早已按元数据制保留 |
| `UNKNOWN` | 47 | history 无 retention 字段，无法判定 |
| `PRUNED` | 37 | 明确 `PRUNED_*` 且 `freed_bytes>0` |
| `MISSING` | 4 | 元数据记为保留/固定父节点，但实体不存在 |

`MISSING` 的 4 条需要重点关注：它们与 `PINNED_PARENT` 语义冲突，说明历史清理至少有一次误删或记录未同步。逐条见 `historical_missing_checkpoints.csv` 中 `status=MISSING` 行。

## 5. 使用建议

- 做任何删除决策前，先按 `project_relative_path` 查本台账，再看 `serving_references` / `benchmark_references` / `downstream_dependencies` 三列。
- 不要把 `EXISTS` 当作可加载；不要把 `METADATA_ONLY` 当作不存在；不要把 `PRUNED` 当作一定没实体（F05 就是反例）。
