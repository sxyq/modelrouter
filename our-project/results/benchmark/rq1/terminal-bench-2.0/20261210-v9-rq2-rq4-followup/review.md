# Terminal-Bench 2.0 RQ1

官方版本：69671fbaac6d67a7ef0dfec016cc38a64ef7a77c；源码：983c051085fab20b2c794dac7048764aa6addea3。

**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**

共40个任务/策略/seed位置；已结束40，运行中0，未开始0，渠道档位不可用0。有效官方任务评分1/0为37/1，缺有效评分 2，原Verifier依赖失败0位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。

已保存原Harbor Trial 48次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。

已知模型参考费$0.54617465、教师$0.00000000，合计$0.54617465；32次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。

费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。

Harbor命令累计墙钟24279.912541秒，内含官方Trial累计24051.478000秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。

按逐题表：2/2题已有结束记录；2题已结束全部4个固定/简单策略；2题已结束全部20个策略。

GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。

本批2题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。

| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | 2题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| laya_trained_off | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.04338017 |
| kev_trained_off | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.05355980 |
| laya_trained_T_only | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.02378664 |
| laya_trained_M_only | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.02643147 |
| laya_trained_H_only | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.03815760 |
| laya_model_then_effort | 2 | 1 | 1 | 1/2 = 50.00% | 2/2 | 50.00%—50.00% | 0 | 0 | 0 | 0 | 0.00803196 |
| laya_pool2_luna_glm | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.01627206 |
| laya_pool2_luna_terra | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.04720660 |
| laya_pool2_glm_terra | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.05244569 |
| kev_trained_T_only | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.01052972 |
| kev_trained_M_only | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.04716340 |
| kev_trained_H_only | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.00836980 |
| kev_model_then_effort | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.03725440 |
| kev_pool2_luna_glm | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.00468200 |
| kev_pool2_luna_terra | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.00638204 |
| kev_pool2_glm_terra | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.03669340 |
| luna_none | 2 | 0 | 0 | 缺有效评分 | 0/2 | 0.00%—100.00% | 2 | 0 | 0 | 0 | 0.00336510 |
| luna_high | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.01435232 |
| glm_low | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.00872788 |
| terra_high | 2 | 2 | 0 | 2/2 = 100.00% | 2/2 | 100.00%—100.00% | 0 | 0 | 0 | 0 | 0.05938260 |

实际执行跨度：2026-12-09T16:29:36.663032+00:00至2026-12-10T20:57:19.920351+00:00，102463.257319秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。


评分覆盖是已取得有效官方评分的任务数/2；通过率区间把其余位置分别按全部未通过或全部通过计算。

已报告输入1,791,803、输出184,481 Token；32次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。

Router本地前向另报告输入1,014,317、输出25,444 Token；0次决策缺用量。其计算费用按A6000资源计量，美元单价未知。

Provider实际报告缓存读取1,212,224 Token；64次请求未报告缓存读取；跨模型物理KV共享未知。

教师请求0次，短评实际输入Router 0次；同一短评可由多次决策消费。

Provider实际额外重试228次；已记录技术恢复8次，涉及5个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。

Provider报告输出超过请求额度5次；其中0个额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。

已记录Router输入截断0次，涉及0个位置；原输入及官方结果保留在逐Episode表。


## 已报告Native Effort差异

以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。

| 请求模型 | 请求Effort | 返回Effort | 请求次数 |
|---|---|---|---:|
| gpt-6-luna | none | medium | 1 |

## Episode结束事件

按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。

| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |
|---|---:|---:|---:|
| AgentTimeoutError | 4 | 0 | 0 |
| NO_RECORDED_ERROR | 33 | 1 | 0 |
| NonZeroAgentExitCodeError | 0 | 0 | 2 |

## 同题训练、教师与消融对照

评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。

| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |
|---|---|---:|---:|---:|---:|---|
| information | laya_trained_off → laya_trained_T_only | 2 | 2/2 | 1 | 1/1 | 0.01758913 / 0.01277340 |
| information | laya_trained_off → laya_trained_M_only | 2 | 2/2 | 1 | 1/1 | 0.01758913 / 0.00918798 |
| information | laya_trained_off → laya_trained_H_only | 2 | 2/2 | 1 | 1/1 | 0.01758913 / 0.01615220 |
| model_then_effort | laya_trained_off → laya_model_then_effort | 2 | 2/1 | 1 | 1/0 | 0.01758913 / 0.00469580 |
| model_pool | laya_trained_off → laya_pool2_luna_glm | 2 | 2/2 | 1 | 1/1 | 0.01758913 / 0.00608951 |
| model_pool | laya_trained_off → laya_pool2_luna_terra | 2 | 2/2 | 1 | 1/1 | 0.01758913 / 0.01522240 |
| model_pool | laya_trained_off → laya_pool2_glm_terra | 2 | 2/2 | 1 | 1/1 | 0.01758913 / 0.00599542 |
| information | kev_trained_off → kev_trained_T_only | 2 | 2/2 | 1 | 1/1 | 0.02699440 / 0.00735523 |
| information | kev_trained_off → kev_trained_M_only | 2 | 2/2 | 2 | 2/2 | 0.05355980 / 0.04716340 |
| information | kev_trained_off → kev_trained_H_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| model_then_effort | kev_trained_off → kev_model_then_effort | 2 | 2/2 | 2 | 2/2 | 0.05355980 / 0.03725440 |
| model_pool | kev_trained_off → kev_pool2_luna_glm | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| model_pool | kev_trained_off → kev_pool2_luna_terra | 2 | 2/2 | 2 | 2/2 | 0.05355980 / 0.00638204 |
| model_pool | kev_trained_off → kev_pool2_glm_terra | 2 | 2/2 | 2 | 2/2 | 0.05355980 / 0.03669340 |
| native_effort | luna_none → luna_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| native_effort | luna_none → luna_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_trained_off | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_trained_off | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_trained_T_only | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_trained_M_only | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_trained_H_only | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_model_then_effort | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_pool2_luna_glm | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_pool2_luna_terra | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → laya_pool2_glm_terra | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_trained_T_only | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_trained_M_only | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_trained_H_only | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_model_then_effort | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_pool2_luna_glm | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_pool2_luna_terra | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_none → kev_pool2_glm_terra | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_trained_off | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_trained_off | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_trained_T_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_trained_M_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_trained_H_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_model_then_effort | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_pool2_luna_glm | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_pool2_luna_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → laya_pool2_glm_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_trained_T_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_trained_M_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_trained_H_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_model_then_effort | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_pool2_luna_glm | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_pool2_luna_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_pool2_glm_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → laya_trained_off | 2 | 2/2 | 1 | 1/1 | 0.00275418 / 0.01758913 |
| fixed_vs_router | glm_low → kev_trained_off | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.05355980 |
| fixed_vs_router | glm_low → laya_trained_T_only | 2 | 2/2 | 1 | 1/1 | 0.00275418 / 0.01277340 |
| fixed_vs_router | glm_low → laya_trained_M_only | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.02643147 |
| fixed_vs_router | glm_low → laya_trained_H_only | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.03815760 |
| fixed_vs_router | glm_low → laya_model_then_effort | 2 | 2/1 | 1 | 1/0 | 0.00275418 / 0.00469580 |
| fixed_vs_router | glm_low → laya_pool2_luna_glm | 2 | 2/2 | 1 | 1/1 | 0.00275418 / 0.00608951 |
| fixed_vs_router | glm_low → laya_pool2_luna_terra | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.04720660 |
| fixed_vs_router | glm_low → laya_pool2_glm_terra | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.05244569 |
| fixed_vs_router | glm_low → kev_trained_T_only | 2 | 2/2 | 1 | 1/1 | 0.00275418 / 0.00735523 |
| fixed_vs_router | glm_low → kev_trained_M_only | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.04716340 |
| fixed_vs_router | glm_low → kev_trained_H_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → kev_model_then_effort | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.03725440 |
| fixed_vs_router | glm_low → kev_pool2_luna_glm | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_low → kev_pool2_luna_terra | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.00638204 |
| fixed_vs_router | glm_low → kev_pool2_glm_terra | 2 | 2/2 | 2 | 2/2 | 0.00872788 / 0.03669340 |
| fixed_vs_router | terra_high → laya_trained_off | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_trained_off | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_trained_T_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_trained_M_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_trained_H_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_model_then_effort | 2 | 2/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_pool2_luna_glm | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_pool2_luna_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → laya_pool2_glm_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_trained_T_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_trained_M_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_trained_H_only | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_model_then_effort | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_pool2_luna_glm | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_pool2_luna_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | terra_high → kev_pool2_glm_terra | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |

## 实际Router动作

以下登记实际选中模型及请求Native Effort；Model-only组固定档位、只选择模型。教师短评输入Router，不直接写入执行模型消息。

- laya_trained_off: `{"glm-5.3-flash:high": 5, "gpt-6.1-terra:high": 11, "gpt-6-luna:high": 3}`
- kev_trained_off: `{"gpt-6.1-terra:medium": 10}`
- laya_trained_T_only: `{"gpt-6.1-terra:high": 5, "gpt-6-luna:high": 8}`
- laya_trained_M_only: `{"gpt-6.1-terra:high": 2, "glm-5.3-flash:high": 23}`
- laya_trained_H_only: `{"gpt-6.1-terra:high": 10}`
- laya_model_then_effort: `{"gpt-6-luna:high": 8}`
- laya_pool2_luna_glm: `{"glm-5.3-flash:high": 9, "gpt-6-luna:high": 5}`
- laya_pool2_luna_terra: `{"gpt-6.1-terra:high": 12}`
- laya_pool2_glm_terra: `{"glm-5.3-flash:high": 18, "gpt-6.1-terra:high": 3}`
- kev_trained_T_only: `{"glm-5.3-flash:max": 15, "gpt-6-luna:medium": 5}`
- kev_trained_M_only: `{"gpt-6.1-terra:medium": 12}`
- kev_trained_H_only: `{"gpt-6-luna:medium": 13}`
- kev_model_then_effort: `{"gpt-6.1-terra:medium": 9, "gpt-6.1-terra:xhigh": 1}`
- kev_pool2_luna_glm: `{"gpt-6-luna:medium": 9, "gpt-6-luna:high": 1}`
- kev_pool2_luna_terra: `{"gpt-6-luna:medium": 8, "gpt-6.1-terra:medium": 1}`
- kev_pool2_glm_terra: `{"gpt-6.1-terra:medium": 11}`
