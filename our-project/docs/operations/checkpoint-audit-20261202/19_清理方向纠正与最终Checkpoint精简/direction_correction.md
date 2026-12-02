# 清理方向纠正（2026-12-03）

## 一、立即废止

即日起，`ai-serving/models` 下**全部模型资产**退出清理范围。此前所有建议删除这些模型的文档、方案、预算条目一律作废，不得作为执行依据。

受影响的历史结论（逐条列出，便于审查对照）：

| 来源 | 原结论 | 状态 |
|---|---|---|
| `13_模型资产专项/README.md` §4 | Krea-2（33.4 GiB）零引用、可回收 | **作废** |
| `13_模型资产专项/README.md` §4 | TripoSG（7.4 GiB）可回收 | **作废** |
| `13_模型资产专项/README.md` §3 | MiniMax-H3 备选变体 123.2 GiB 可回收 | **作废** |
| `17_.../plan_S2_aggressive.csv` U06/U07 | 删除 Krea-2、TripoSG | **作废** |
| `17_.../plan_S3_deep_cleanup.csv` U12/U13/U15/U16/U17 | 删除 MiniMax-H3 备选变体 | **作废** |
| `17_.../plan_S4_minimal.csv` U21 | 删除 Drama3 | **作废** |
| `17_.../README.md` §1 四档总量 | S2 94.47 / S3 296.63 / S4 471.39 | **被 19 号目录取代** |

## 二、绝对保护清单

`ai_serving_protection.csv` 已登记，包含：

| 模型族 | GiB | 强制状态 |
|---|---:|---|
| MiniMax-H3（全部任务变体 + 4 种量化精度） | 198.9 | ABSOLUTE_PROTECTED |
| Krea-2 | 33.4 | ABSOLUTE_PROTECTED |
| Drama3 | 22.4 | ABSOLUTE_PROTECTED |
| TripoSG | 7.4 | ABSOLUTE_PROTECTED |
| Breeze-TTS-2 | 7.2 | ABSOLUTE_PROTECTED |
| Qwen-Image-2.1-LoRAs | 0.1 | ABSOLUTE_PROTECTED |
| **合计** | **269.3** | 不得删除、压缩转换、修改、迁移 |

保护不依赖于："当前是否有服务引用"、"是否能重新下载"、"是否是备用版本"。

## 三、新的清理重心

ModelRouter 的 43 个实体 checkpoint，目标 8–12 个，最终定为 **11 个**。

判定顺序（不再机械套用 Top-5 / 全部父节点）：

1. 当前服务实际加载 → 必须留
2. 正式论文实验使用的实体 → 必须留
3. 训练基座（无它则无法重训） → 必须留
4. 唯一续训断点 → 留
5. 最新代表 → 留
6. 其余 → 全部转元数据

## 四、与旧方案的核心差异

| 维度 | 旧方案（第一/二轮） | 新方案 |
|---|---|---|
| ai-serving | 部分模型列为可删 | 全量冻结 |
| checkpoint 保留数 | A 档 30、B 档 25、C 档 6 | 统一 11 |
| 血统观 | 尽量保留父节点 | 只留实际依赖，父节点转元数据 |
| Top-5 旧核心 | 保留 2 个 | 删除 |
| 预算上限 | 471 GiB | 255 GiB（含 Docker 停机项） |

## 五、不改变的部分

- 仍然**不执行**任何删除；
- 仍然要求科研记录完整归档（见 `research_archive/`）；
- 仍然禁止 Docker 清理、Git GC、历史重写；
- 仍然需要独立审查 Agent 复核后再由用户批准。

## 6. 第 3 版修正（2026-12-03，独立审查意见）

| 项 | 第 2 版 | 第 3 版 |
|---|---|---|
| 保留实体 | 11 | **12**（新增 `KEV-V8-R11`） |
| 精简实体 | 32 | **31** |
| 删除文件 | 254（含 211 个非二进制） | **41（仅权重/优化器）** |
| 释放 | 21.30 GiB | **20.755 GiB** |
| 科研归档 | 43 份，Kev 字段多为空 | 43 份，嵌入 250 份原始文档 |

`KEV-V8-R11` 改为保留的依据：`training_research.md` 第 33、75、137、151、175 行将其与 `F11-e01` 并列为
"历史固定验证集 + 接续科研代表"；其 `val_metrics.json` 记录的协议为 `KEV_FIXED_VAL_JSONL`，
`training_metrics.json` 记录 4,269 条样本 / 1,068 步 / 8,181 s，是本项目唯一保留完整 Kev V8 验证链的实体。

`delete_files.csv` 的 254 行清单已作废：其中 211 行是 JSON / JSONL / Markdown / Tokenizer / 日志，
按审查意见不得删除。旧清单保留为 `delete_files_superseded_254_rows.csv`（`executable=NO`）仅作留档。
