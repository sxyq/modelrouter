# Terminal-Bench 2.0 RQ1

官方版本：69671fbaac6d67a7ef0dfec016cc38a64ef7a77c；源码：983c051085fab20b2c794dac7048764aa6addea3。

**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**

共26个任务/策略/seed位置；已结束26，运行中0，未开始0，渠道档位不可用0。有效官方任务评分1/0为20/4，缺有效评分 2，原Verifier依赖失败0位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。

已保存原Harbor Trial 38次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。

已知模型参考费$0.43082017、教师$0.00000000，合计$0.43082017；35次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。

费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。

Harbor命令累计墙钟21078.343700秒，内含官方Trial累计20885.644800秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。

按逐题表：2/2题已有结束记录；2题已结束全部13个策略。

GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。

本批2题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。

| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | 2题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| laya_supervision_S1 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.03672940 |
| laya_supervision_S2 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.03481515 |
| laya_supervision_S3 | 2 | 1 | 1 | 1/2 = 50.00% | 2/2 | 50.00%—50.00% | 0 | 0 | 0 | 0 | 0.02077458 |
| laya_supervision_S1_S2 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.04094540 |
| laya_supervision_S1_S3 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.03547820 |
| laya_supervision_S2_S3 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.04385521 |
| kev_supervision_S1 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.00771376 |
| kev_supervision_S2 | 2 | 0 | 2 | 0/2 = 0.00% | 2/2 | 0.00%—0.00% | 0 | 0 | 0 | 0 | 0.00540813 |
| kev_supervision_S3 | 2 | 1 | 1 | 1/2 = 50.00% | 2/2 | 50.00%—50.00% | 0 | 0 | 0 | 0 | 0.00452372 |
| kev_supervision_S1_S2 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.01144948 |
| kev_supervision_S1_S3 | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.04750614 |
| kev_supervision_S2_S3 | 2 | 0 | 0 | 缺有效评分 | 0/2 | 0.00%—100.00% | 2 | 0 | 0 | 0 | 0.07986820 |
| kev_supervision_full | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.06175280 |

实际执行跨度：2026-12-10T09:44:40.383132+00:00至2026-12-10T23:19:03.551575+00:00，48863.168443秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。


评分覆盖是已取得有效官方评分的任务数/2；通过率区间把其余位置分别按全部未通过或全部通过计算。

已报告输入1,120,769、输出129,261 Token；35次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。

Router本地前向另报告输入1,461,649、输出24,617 Token；0次决策缺用量。其计算费用按A6000资源计量，美元单价未知。

Provider实际报告缓存读取690,528 Token；79次请求未报告缓存读取；跨模型物理KV共享未知。

教师请求0次，短评实际输入Router 0次；同一短评可由多次决策消费。

Provider实际额外重试368次；已记录技术恢复12次，涉及12个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。

Provider报告输出超过请求额度2次；其中0个额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。

已记录Router输入截断0次，涉及0个位置；原输入及官方结果保留在逐Episode表。


## 已报告Native Effort差异

以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。

| 请求模型 | 请求Effort | 返回Effort | 请求次数 |
|---|---|---|---:|
| gpt-6.1-terra | none | medium | 2 |

## Episode结束事件

按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。

| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |
|---|---:|---:|---:|
| AgentTimeoutError | 3 | 0 | 0 |
| NO_RECORDED_ERROR | 17 | 4 | 0 |
| NonZeroAgentExitCodeError | 0 | 0 | 2 |

## 同题训练、教师与消融对照

评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。

| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |
|---|---|---:|---:|---:|---:|---|
| fixed_vs_router | luna_none → laya_supervision_S1 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_supervision_S2 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_supervision_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_supervision_S1_S2 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_supervision_S1_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_supervision_S2_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_S1 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_S2 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_S1_S2 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_S1_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_S2_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_supervision_full | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_supervision_S1 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_supervision_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_supervision_S3 | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_supervision_S1_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_supervision_S1_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_supervision_S2_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_S1 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_S2 | 2 | 2/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_S3 | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_S1_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_S1_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_S2_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_supervision_full | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_supervision_S1 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_supervision_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_supervision_S3 | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_supervision_S1_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_supervision_S1_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_supervision_S2_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → kev_supervision_S1 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → kev_supervision_S2 | 2 | 2/0 | 2 | 2/0 | 0.00872788 / 0.00540813 |
| fixed_vs_router | glm_low → kev_supervision_S3 | 2 | 2/1 | 1 | 1/0 | 0.00597370 / 0.00195086 |
| fixed_vs_router | glm_low → kev_supervision_S1_S2 | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.01144948 |
| fixed_vs_router | glm_low → kev_supervision_S1_S3 | 2 | 2/2 | 1 | 1/1 | 0.00275418 / 0.01785546 |
| fixed_vs_router | glm_low → kev_supervision_S2_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → kev_supervision_full | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.06175280 |
| fixed_vs_router | terra_high → laya_supervision_S1 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_supervision_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_supervision_S3 | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_supervision_S1_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_supervision_S1_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_supervision_S2_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_S1 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_S2 | 2 | 2/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_S3 | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_S1_S2 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_S1_S3 | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_S2_S3 | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_supervision_full | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |

## 实际Router动作

以下登记实际选中模型及请求Native Effort；Model-only组固定档位、只选择模型。教师短评输入Router，不直接写入执行模型消息。

- laya_supervision_S1: `{"glm-5.3-flash:high": 5, "gpt-6.1-terra:high": 6, "gpt-6-luna:high": 7}`
- laya_supervision_S2: `{"glm-5.3-flash:high": 8, "gpt-6.1-terra:high": 5, "gpt-6-luna:high": 8}`
- laya_supervision_S3: `{"glm-5.3-flash:high": 9, "gpt-6-luna:high": 8, "gpt-6.1-terra:high": 2}`
- laya_supervision_S1_S2: `{"glm-5.3-flash:high": 7, "gpt-6.1-terra:high": 11}`
- laya_supervision_S1_S3: `{"glm-5.3-flash:high": 13, "gpt-6-luna:high": 5, "gpt-6.1-terra:high": 6}`
- laya_supervision_S2_S3: `{"glm-5.3-flash:high": 8, "gpt-6-luna:high": 11, "gpt-6.1-terra:high": 6}`
- kev_supervision_S1: `{"gpt-6-luna:xhigh": 8, "gpt-6-luna:high": 4}`
- kev_supervision_S2: `{"glm-5.3-flash:low": 13}`
- kev_supervision_S3: `{"gpt-6-luna:low": 13}`
- kev_supervision_S1_S2: `{"gpt-6.1-terra:high": 3, "gpt-6-luna:high": 8}`
- kev_supervision_S1_S3: `{"gpt-6.1-terra:high": 10, "gpt-6-luna:high": 4}`
- kev_supervision_S2_S3: `{"gpt-6.1-terra:none": 6, "gpt-6.1-terra:max": 1}`
- kev_supervision_full: `{"gpt-6.1-terra:medium": 10}`
