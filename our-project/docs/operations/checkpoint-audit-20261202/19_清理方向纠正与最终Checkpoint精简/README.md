# 19 清理方向纠正与最终 Checkpoint 精简

> 本目录取代此前所有涉及 **ai-serving 模型** 的清理建议，并给出 ModelRouter 43 个检查点的最终逐项决策。
> **本轮不执行删除**，只产出白名单与证据。

## 1. 方向纠正（三条）

1. **ai-serving/models 全量冻结**：6 个模型族、269.3 GiB，无论是否被引用、是否可重下载、是否备用版本，一律 `ABSOLUTE_PROTECTED`。此前 S2/S3/S4 中与之相关的 164.0 GiB 预算全部作废。
2. **清理重心转为 ModelRouter checkpoint**：43 → **11** 个实体，释放 **21.30 GiB**（254 个文件）。
3. **科研记录不随权重走**：被删的 32 个实体，每个都有一份完整归档 JSON（原始配置、逐 epoch 指标、血缘、权重 SHA256）。

## 2. 最终保留清单（11 个）

| # | checkpoint | GiB | 理由 |
|---:|---|---:|---|
| 1 | `LAYA-BASE-421M`（models/laya-421m） | 0.78 | 全部 Laya 训练基座 |
| 2 | `KEV-BASE-ADAPTER` | 0.13 | Serving 直接加载 |
| 3 | `QWEN35-4B-BASE` | 8.68 | Kev 共享基座，进程 mmap |
| 4 | `F05-e01` | 0.78 | Port 8000 实际加载 |
| 5 | `F11-e01` | 0.78 | 旧固定 Val 最佳，历史对照 |
| 6 | `F15-e01` | 3.92 | 唯一可续训断点（含 optim） |
| 7 | `V9_LAYA_STEP_010-e03` | 0.78 | V9 步骤链最新代表 |
| 8 | `V9-K3-GLM-LAYA-20261108` | 0.78 | RQ1 11-08 正式（seed42） |
| 9 | `V9-K3-GLM-KEV-20261108` | 0.13 | 同上 Kev |
| 10 | `V9-K3-GLM-LAYA-20261111` | 0.78 | RQ1 11-11 正式（seed43） |
| 11 | `V9-K3-GLM-KEV-20261111` | 0.13 | 同上 Kev |

合计 **17.67 GiB**（其中基座 9.59 GiB，训练产物 8.08 GiB）。

## 3. 删除清单（32 个实体 / 254 文件 / 21.30 GiB）

按类别：

| 类别 | 实体数 | 代表 | 理由 |
|---|---:|---|---|
| 历史 V8 候选权重 | 8 | `KEV-V8-R01/R11/R12`、`C03/C04`、`EXT-01`、`V9-001`、smoke/test | 被 C03/C04 与 GLM 池取代 |
| V9 中间步骤 | 8 | `STEP_002/003/004/006/007/008/009`、`V9_LAYA_001` | 被 STEP_010 与 GLM 实体取代 |
| 被取代的中间 epoch | 6 | `F12-e01/e02`、`F13-e01/e02`、`F14-e01/e02` | 元数据已记 METADATA_ONLY |
| 失败恢复点 | 1 | `F14-TEMP-RECOVERY` | 无恢复计划，含 3.1 GiB optim |
| 重复导出 | 1 | `V9-K3-GLM-LAYA-20261111/checkpoint_latest` | 与主权重 sha256 相同（0.79 GiB） |
| 旧核心池 | 2 | `P0_B01_C01`、`P0_B03_C01` | 无活动引用 |
| 课程父权重 | 2 | `R1-e01`、`R2-e01` | 课程链已结束 |
| HY4 历史池 | 2 | `V9-K3-LAYA/KEV-20261107` | 非当前正式代表 |
| 不完整实体 | 1 | `KEV-V8-EXT-01-CHECKPOINT` | 只有 head.pt |
| 其他 | 1 | `V9-K3-GLM-LAYA-20261111-latest` | 重复实体的目录登记 |

逐文件精确路径见 `delete_files.csv`（254 行，含大小、是否符号链接）。

## 4. 科研归档

`research_archive/` 下 43 个 JSON（11 个保留 + 32 个删除），每份包含：

- `run_id` / `protocol_version` / `base_model` / `seed` / `status`
- `layers` / `supervision_classes` / `total_eligible_items`
- `config`（run.json 的完整训练超参）或 `rl_agent_config.training`
- `history_entry`（该 epoch 的完整验证指标、global_step、retention 状态）
- `epoch_metrics_present` / `recovery_state_present`
- `weights_sha256` / `weight_file_inventory` / `logical_size_bytes`
- `validation_metrics`（S1/S2/S3 的 accuracy/loss/brier/ece）

索引与哈希见 `research_archive_index.csv`。

## 5. 修正后的预算（不含 ai-serving）

| 方案 | 释放 GiB | 构成 |
|---|---:|---|
| S1 | **33.60** | checkpoint 21.30 + 回收站 1.2 + 缓存 7.0 + 临时 4.1 |
| S2 | **73.88** | S1 + verifier 缓存 31.4 + 闲置环境 8.88 |
| S3 | **143.48** | S2 + 归档后清 benchmark 46.3 + 公开数据 23.3 |
| S4 | **254.78** | S3 + Docker VM 111.3（需停机 shrink） |

对比作废方案：S2 94.47→73.88（−20.59），S3 296.63→143.48（−153.15），S4 471.39→254.78（−216.61）。差额全部来自 ai-serving 模型被移出清理范围。

详见 `budget_recalculated.json`、`superseded_plans.md`。

## 6. 文件索引

| 文件 | 内容 |
|---|---|
| `direction_correction.md` | 方向纠正与作废说明 |
| `ai_serving_protection.csv` | 6 个模型族强制保护清单 |
| `checkpoint_decisions.csv` | 43 行逐项决策（保留/删除 + 理由 + 依赖 + 哈希） |
| `keep_list.csv` | 11 行保留清单 |
| `drop_list.csv` | 32 行删除清单 |
| `delete_files.csv` | 254 行文件级精确清单 |
| `research_archive/` | 43 份元数据归档 JSON |
| `research_archive_index.csv` | 归档索引（含 sha256） |
| `loss_statement.md` | 明确丧失的复现能力 |
| `budget_recalculated.json` | 修正预算 |
| `superseded_plans.md` | 旧方案逐条作废对照 |
| `summary.json` | 机器可读汇总 |
