# 03 原始训练资料

## 1. 本次归档的内容

| 文件 | 覆盖 | 字段 |
|---|---|---|
| `run_index.csv` | 129 个 Run | run_id / 路径 / 家族 / 状态 / 协议 / 基座 / seed / layers / 监督类别 / 数据量 / 起止时间 / epoch 数 / best / 恢复模式 / 父检查点 / encoder_lr / head_lr / micro_batch / grad_accum / weight_decay / grad_clip / loss / freeze_encoder / updates / hours / 架构 / head_layers / max_len / amp_dtype / eval_items |
| `laya/laya_runs.csv` | 95 个 Laya V8 Run | 同上 |
| `other/v9_laya_runs.csv` | 16 个 V9 Run | 同上 |
| `kev/kev_runs.csv` | 1 个有 `run.json` 的 Kev Run（`KEV-V8-EXT-01`） | 同上 |
| `kev/kev_candidates.csv` | 26 个 Kev 候选 | 状态 / 训练评价状态 / optimizer_steps / records / wall_seconds / acc / nll / checkpoint_path / init_from / retention |
| `parameter_comparison.csv` | 9 组不同参数签名 | 学习率、batch、权重衰减、loss、freeze_encoder 的组合分布 |

## 2. 参数来源与可信度

- **Laya**：`run.json` 的 `config` 字段最完整（`micro_batch / grad_accum / encoder_lr / head_lr / weight_decay / loss / freeze_encoder`），并有 `history[]` 逐 epoch 指标。129 个 Run 中 125 个能取到学习率。
- **V9**：`train_report.json` 的 `training` 段记录 `epochs / micro_batch / grad_accum / encoder_lr / head_lr / min_lr / weight_decay / grad_clip / loss`，`rl_agent_config.json` 记录架构（`answerdotai/ModernBERT-large`、`head_layers=2`、`max_len=8192`、`amp_dtype=bf16`）与 `updates=7313`。
- **Kev**：多数 Run 没有 `run.json`，参数以 `results/training/kev/candidate_ledger.json` 的 `recipe` 为准；该账本 2026-10-29 更新，26 项候选，含 `source_git_sha`（多为 `null`）。

## 3. 明显缺口（不猜、不补）

| 缺口 | 影响 | 状态 |
|---|---|---|
| 118 个 Kev Run 无 `run.json` | 无法逐 Run 给出学习率/batch | 只能引用候选账本 |
| 绝大多数 Run 无 `training_source_commit` | 无法把 checkpoint 钉到源码版本 | UNKNOWN |
| 无 `training_data_sha256` | 无法证明数据版本一致性 | UNKNOWN |
| 无 `trainer_state.json` / `training_args.json` | 无法还原优化器超参与调度器状态 | 目录内不存在 |
| `checkpoint_manifest.json` 只在部分父目录存在 | 逐 epoch 的 retention 决策不完整 | 见 `../06_核验与交接/missing_evidence.csv` |

## 4. 结论

原始训练参数“能归档的都归档了”，但**不足以支撑逐 checkpoint 的完整复现**：缺的是源码 commit 与数据哈希这两个关键锚点。这一点直接限制了 B/C 档“删除后可复现”的论证强度，因此本审计把“可复现”一律降级为“有元数据可查”。
