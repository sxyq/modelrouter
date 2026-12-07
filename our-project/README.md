# ModelRouter 自有项目目录

`our-project/` 汇集项目代码、数据规范、真实实验结果和科研文档。当前研究以单 Agent 执行中的模型×Provider 原生档位联合选择为中心；完整任务仍由原 Harbor、Mini-SWE 与 Evaluator 链路执行。

## 统一文献入口

题录、PDF 版本与逐篇原文证据共用 Project-Code-Generation v2 文献根：[固定 v2 commit 124dc5884f1664bac569b06bb8fad96a824ecc18 的管理规则](https://github.com/sxyq/Project-Code-Generation/tree/124dc5884f1664bac569b06bb8fad96a824ecc18/论文与汇报/参考文献)。按 `library_id/version_id` 执行 `python3 scripts/literature.py L0390 v01` 可返回指定本机 PDF 路径；可用 `LITERATURE_ROOT` 指定本机根目录。不复制整库；本项目仅保留合并后仍有独立用途的相关工作论述与开源实现来源。

## 当前研究入口

- [项目现状](planning/PROJECT_STATUS.md)：最新真实执行、训练状态和仍缺结果。
- [研究总纲](planning/RESEARCH_OVERVIEW.md)：五个 RQ、单 Agent 方法与证据边界。
- [论文实验与图表规划](../汇报/汇报三/ModelRouter论文实验与图表规划.md)：保留 Fig.1–8、Table 1–12 结构。
- [结果入口](results/README.md)：按实验批次查看原始报告与结果。
- [正式2.0结果](results/benchmark/README.md)：Model-only Seed43、联合Seed43、历史Seed42及两题follow-up的官方成绩、费用和同题比较；[原队列接续](results/iterations/20261107-v9-full-method/next_execution.md)保留剩余恢复位置。
- 现有四批重析：[RQ2候选动作](results/benchmarks/rq2_review.md)、[RQ3路由粒度](results/benchmark/rq3/review.md)、[RQ4系统消融](results/benchmarks/rq4_review.md)、[RQ5工作负载](results/benchmarks/rq5_review.md)。各报告保留来源批次、评分及费用分母。
- [全项目数据与成果](data/README.md)：已探索来源、公开全量、自有调用、训练材料及实际用途。
- [模型版本与当前训练](results/training/training_research.md)：原始/研究/旧参考/Serving/F15恢复，以及全量实体和候选记录。
- [数据来源及许可](data/DATA_SOURCE_AND_POLICY_REGISTRY.md)：来源登记与使用信息。

RQ3 正式研究单 Agent 阶段识别、真实子任务边界及生成决策粒度。`inspect/modify/verify/recover` 是执行阶段标签，本身不是任务拆分；只有原任务或现有执行记录中可辨认的子任务边界才作为拆分单位。取消多 Agent 架构、角色分工、handoff 和 Agent 数量变量。

## 模型候选与能力证据

当前候选为 `gpt-6-luna`、`glm-5.3-flash` 与 `gpt-6.1-terra`，Registry登记15个Model×Native Effort组合。GLM已绑定唯一私人配置的Colink，Chat Completions使用low/high/max；三档均已有实际工具和完整Harbor官方Reward 1，返回Effort未报告。Luna Max返回xhigh及Terra none返回medium的原记录保持。每批动作由统一Registry和Provider派生，登记数量不代表渠道逐档独立确认。旧HY4结果保留历史身份。

AA沿现有TTL自动更新、force刷新、STALE和同批固定snapshot_id机制，Registry派生目标并进入Laya/Kev的M输入，不逐生成联网。本批固定v7/130指标/Intelligence Index5.0.1；Luna/Terra各六档，GLM仅Max，Low/High缺测。授权AA API Key尚缺，没有借用其他模型或档位成绩。

实验结果必须区分模型执行、教师、Router 与环境费用；供应商 Usage、返回身份、终局和不完整费用按原记录表达。旧 Model-only、HY4、映射和多 Agent 相关数据保留原始身份，不重写为新池联合监督。

## 目录职责

| 目录 | 实际内容 |
|---|---|
| `code/src/modelrouter/` | 唯一正式Python包；[包职责](code/README.md) |
| `code/tests/` | 既有测试；目录整理不新增测试或运行体系 |
| `code/data/v9/` | Registry配置、AA版本和原Prepare材料；私人原始响应及prepared不公开 |
| `data/` | 来源、公开预览、自有调用、清洗与训练材料索引；[数据分类](data/README.md#5-数据实际放在哪里) |
| `experiments/configs/`、`manifests/`、`protocols/` | 原实验配置、数据登记、实验方法 |
| `results/iterations/` | 按原日期/批次保留完整任务、训练、步骤、编码及失败证据 |
| `results/training/`、`serving/` | 参数版本、训练指标、恢复、Serving运行事实 |
| `results/benchmark/`、`benchmarks/`、`baselines/`、`agent_trials/` | 任务进度入口、历史图表及原比较记录；性质按各README/原报告 |
| `planning/` | 四份现行规划及早期历史方案 |
| `literature/`、`external/` | 待归并的路由研究论述、第三方项目登记及展示素材；题录、论文版本与逐篇证据统一入口见上 |
| `docs/` | 历史架构与运行资料；过时Docker文档合并到`docs/operations/legacy/` |
| `dashboard/`、`汇报/` | 现有看板、组会资料及展示素材 |
| `.runtime/`、`code/.runtime/` | 本地依赖和运行数据，保持私有原位置 |

2026-10-18 的 V8 执行协议、目录迁移清单、双子代理计划和旧候选矩阵仅供追溯，不能覆盖本 README 和上述现行入口。正式实验只经 Harbor `DefaultAgent` 与原 Evaluator；旧 `agent/legacy.py` 留作历史但不导出或调用，已删除的 development 命令、`sandbox/canary_verifier.py` 和 `experiments/harbor` 同名 shim 不是入口。旧 Mock `pwd`/`fix-git` 分数只保留历史记录，不推荐为 smoke 命令。
