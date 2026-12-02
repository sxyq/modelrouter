# 05 清理策略审查与三档预案

> 本目录只给方案，不执行。所有 `action=DROP` 都是**建议**，需独立审查 Agent 与用户二次确认。

## 1. 现行策略审查

见 `existing_retention_policy_review.md`。核心结论：

- 磁盘 12.7% free 已低于 20% 停止线，`pre_run_disk_check()` 会**真实删除**（`dry_run=False`）。
- Serving 权重 `F05-e01` 不在任何强制保护类。
- 独立 pruner 默认只保 5 个旧协议 Top-5，其余全部可删。

## 2. 保护清单

`protected_checkpoints.csv`：29 个 `KEEP` 实体（另有 1 个 HOLD 在 A 档中一并保留），含 Serving 3 个、正式 RQ 4 个、恢复点 1 个、课程父权重 2 个、旧核心 2 个、V9 步骤链 7 个、Kev 正式 6 个、基座 3 个。

## 3. 三档方案

### A 档 · 保守（推荐先执行）

保留：全部正式实验、Serving、关键历史对照、独立科研版本、必要恢复状态。
清理：仅精确重复、失败尝试、明确无依赖的中间 epoch、smoke/test。

| 指标 | 值 |
|---|---:|
| 保留实体 | 30（含 1 个 HOLD） |
| 拟释放 | 12.02 GiB |
| 剩余实体权重 | 26.55 GiB |
| 主要释放项 | F14 失败恢复点 3.7 GiB、F12/F13/F14 六个 epoch 4.7 GiB、STEP_007/008 1.6 GiB、V9_LAYA_001 0.8 GiB、重复副本 0.8 GiB、smoke/test 0.25 GiB |

风险：无。不触碰 Serving、RQ、恢复点、课程父权重。

### B 档 · 科研核心

在 A 的基础上，把非必要的中间 epoch 与旧候选转为“仅元数据”，保留正式论文与后续研究真正需要的实体。

| 指标 | 值 |
|---|---:|
| 保留实体 | 25（另 1 个 HOLD） |
| 拟释放 | 13.84 GiB |
| 剩余实体权重 | 24.72 GiB |
| 相对 A 多删 | `V9_LAYA_001`、`STEP_003`、`STEP_006/007/008`、`F12-F14`、`KEV-V8-R01/R12`、`KEV-V9-001`、HY4 两个实体 |

风险：中。HY4 池与部分 Kev 候选将不可复跑；`STEP_003` 是链条中间节点，删除后 STEP_004 的来源只能靠元数据说明。

### C 档 · 极限精简

只保留“能跑起来的最小集 + 最新正式代表”。

| 指标 | 值 |
|---|---:|
| 保留实体 | 6 |
| 拟释放 | 27.28 GiB |
| 剩余实体权重 | 11.29 GiB |
| 保留 | `models/laya-421m`、`models/kev-4b-adapter`、`models/qwen3.5-4b-base`、`F05-e01`、`V9-K3-GLM-LAYA-20261111`、`V9-K3-GLM-KEV-20261111` |

**明确丧失**：11-08 批（seed42）无法复跑；全部 V8 候选、旧核心池、课程父权重、V9 步骤链不可复现；HY4 对照消失；`F15` 断点续训不可用。
不建议在论文定稿前采用。

## 4. HOLD_FOR_REVIEW

| 实体 | 原因 |
|---|---|
| `KEV-V8-EXT-01/checkpoint`（5.38 MB） | 只有 `head.pt`，缺 adapter 权重；是残缺证据还是历史 head-only 产物，需人工判定 |

## 5. 空间预测

`storage_projection.json`：

| 方案 | 保留 GiB | 释放 GiB | HOLD GiB | 执行后 checkpoint 占用量 |
|---|---:|---:|---:|---:|
| A | 26.55 | 12.02 | 0 | 26.55 |
| B | 24.72 | 13.84 | 0.005 | 24.72 |
| C | 11.29 | 27.28 | 0.005 | 11.29 |

注意：checkpoint 只占 38.57 GiB。即便执行 C 档，磁盘也只能从 87% 降到约 86.3%（释放 27.28 GiB / 3.44 TiB）。**真正的空间杠杆在 Docker 镜像（119.5 GB 可回收）与 benchmark 产物（45 GiB）**，但前者被本轮约束禁止，后者属于研究证据，不建议动。

## 6. 执行前置条件（缺一不可）

1. 修复 `pre_run_disk_check()` 的自动真实删除行为。
2. 给 `is_mandatory_checkpoint()` 增加 serving / benchmark 保护。
3. 把 `F05-e01` 的 `retention_status` 从 `PRUNED_LOW_SCORE` 纠正为 `RETAINED_BEST`（或新增 `ACTIVE_SERVING`）。
4. 先按 A 档执行并观察一周，再评估 B 档。
