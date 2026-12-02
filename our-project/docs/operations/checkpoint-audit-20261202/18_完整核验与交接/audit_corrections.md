# 审计纠错（audit_corrections）

本轮对上一轮结论做了三处实质纠正，全部有原始文件证据。

## C1 · V9 的 7313 updates 不是本次增量

**上一轮错误**：把 `rl_agent_config.json` 的 `training.updates = 7313` 当成 V9 实体本次训练的更新次数，与文档里的 "17/18 updates" 并列，读者会误以为一个 17、一个 7313。

**实际证据**：

```
runs/V9-K3-LAYA-20261107/rl_agent_config.json        updates = 7313
runs/V9-K3-GLM-LAYA-20261108/rl_agent_config.json    updates = 7313
runs/V9-K3-GLM-LAYA-20261111/rl_agent_config.json    updates = 7313
```

三个不同日期的实体，`updates` 完全一致，且 `fine_tuned_from_checkpoint = true`。说明 **7313 是从父权重继承下来的累计常量，不是本次迭代次数**。

**真实增量**来自训练记录：

| 批次 | 来源 | 值 |
|---|---|---:|
| 11-08 Laya | `results/iterations/20261108-v9-k3-training/laya_training.json` → `train_items` | 17 |
| 11-08 Kev | `.../kev_training.json` → `optimizer_steps` / `records_seen` | 17 / 17 |
| 11-11 | 同目录 18 行声明 | 18 |

**修正结论**：V9 的本次增量是 **17（11-08）/ 18（11-11）**，batch=1、grad_accum=1、1 epoch，即 17/18 个优化步。7313 只能作为"父权重累计步数"记录，且该字段在三个实体上无法区分，**不能用于区分版本**。

## C2 · Kev 候选账本指标提取不完整

**上一轮错误**：`kev_candidates.csv` 的 `acc` / `nll` 两列为空。

**原因**：指标嵌在 `metrics.report.clean.{acc,nll,brier,ece}`，而上一轮取的是 `metrics.accuracy` 这种不存在的路径。

**修正**：本轮重新生成 `03_原始训练资料/kev/kev_candidates.csv`：

- 26 个候选，**20 个有完整验证指标**（`val_n` / `val_acc` / `val_nll` / `val_brier` / `val_ece`）；
- 验证集 `KEV_FIXED_VAL_JSONL`，n = 9,330；
- 例：C03 `acc=0.57160, nll=1.07955, brier=0.53753, ece=0.05105`；C04 `acc=0.57117, nll=1.08730`。

## C3 · Kev 源码版本并非全部缺失

**上一轮错误**：记为"source_git_sha 普遍为 null，无法钉版本"。

**实际**：26 个候选里 **17 个有明确 SHA**：

| 候选 | source_git_sha |
|---|---|
| R01–R16 | `7f6b683cca7e070b266a082fa69deb8bcb438af3` |
| C09 | `520ff8b0c44312107005ad9a18fefbfb209b48be` |
| C03 / C04 | `UNKNOWN`（recipe 中确实为 null） |

**修正结论**：R 系列 16 个候选可精确钉到 `7f6b683`，C09 钉到 `520ff8b`；只有 C03/C04 两个正式完成的候选缺 SHA，这是真正的缺口，应优先补。

## C4 · 补充：上一轮"204 条 MISSING"表述

上一轮 `historical_missing_checkpoints.csv` 的 `MISSING` 只有 4 条（P0 旧核心），另有 47 条 `UNKNOWN` 是 history 缺字段。本轮未改变该结论，但在 `02_模型检查点/README.md` 中已注明 `MISSING` 与 `UNKNOWN` 的区别，避免混用。

## C5 · 补充：路由/.runtime 增长

上一轮 213 GiB，本轮 229.8 GiB，增量来自 `verifier-dependencies` 15 → 31.4 GiB。这不是统计口径变化，是本轮扫描时 benchmark 正在写缓存。已在 `11_用户空间总览/storage_accounting.md` 说明。

## 影响评估

| 纠正 | 影响范围 | 是否改变清理结论 |
|---|---|---|
| C1 | 03 号目录 run 参数、13 号目录 V9 实体说明 | 否（V9 实体仍全部保留） |
| C2 | 03/kev 候选表 | 否（指标补齐后 C03/C04 仍是最好） |
| C3 | 03/kev 版本溯源 | 是（复现性从"全缺"改为"17/26 可钉"） |
| C4 | 02 号目录状态语义 | 否 |
| C5 | 11 号目录数字 | 否 |
