# Terminal-Bench 2.0 RQ1

官方版本：69671fbaac6d67a7ef0dfec016cc38a64ef7a77c；源码：eaaa15cf03802a5202afd8d4e7aaa7e20c824669。

**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**

共1513个任务/策略/seed位置；已结束1512，运行中1，未开始0，渠道档位不可用0。有效官方任务评分1/0为510/545，缺有效评分 457，原Verifier依赖失败0位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。

已保存原Harbor Trial 3632次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。

已知模型参考费$78.25202010、教师$0.18144383，合计$78.43346392；2413次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。

费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。

Harbor命令累计墙钟2053902.297835秒，内含官方Trial累计2031749.692982秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。

按逐题表：89/89题已有结束记录；89题已结束全部9个固定/简单策略；88题已结束全部17个策略。

GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。

本批89题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。

| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | 89题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| glm_low | 89 | 42 | 45 | 42/87 = 48.28% | 87/89 | 47.19%—49.44% | 2 | 0 | 0 | 0 | 2.49734324 |
| glm_high | 89 | 38 | 45 | 38/83 = 45.78% | 83/89 | 42.70%—49.44% | 6 | 0 | 0 | 0 | 3.92025507 |
| glm_max | 89 | 37 | 46 | 37/83 = 44.58% | 83/89 | 41.57%—48.31% | 6 | 0 | 0 | 0 | 3.79743489 |
| luna_low | 89 | 21 | 61 | 21/82 = 25.61% | 82/89 | 23.60%—31.46% | 7 | 0 | 0 | 0 | 0.46549255 |
| luna_high | 89 | 30 | 51 | 30/81 = 37.04% | 81/89 | 33.71%—42.70% | 8 | 0 | 0 | 0 | 1.28257226 |
| luna_max | 89 | 33 | 44 | 33/77 = 42.86% | 77/89 | 37.08%—50.56% | 12 | 0 | 0 | 0 | 3.19304386 |
| terra_high | 89 | 52 | 31 | 52/83 = 62.65% | 83/89 | 58.43%—65.17% | 6 | 0 | 0 | 0 | 11.10484360 |
| luna_xhigh | 89 | 42 | 40 | 42/82 = 51.22% | 82/89 | 47.19%—55.06% | 7 | 0 | 0 | 0 | 2.50013015 |
| rule_sticky | 89 | 60 | 24 | 60/84 = 71.43% | 84/89 | 67.42%—73.03% | 5 | 0 | 0 | 0 | 6.93345613 |
| laya_original_off | 89 | 15 | 11 | 15/26 = 57.69% | 26/89 | 16.85%—87.64% | 63 | 0 | 0 | 0 | 2.33881913 |
| laya_original_on | 89 | 11 | 12 | 11/23 = 47.83% | 23/89 | 12.36%—86.52% | 66 | 0 | 0 | 0 | 2.24300382 |
| laya_trained_off | 89 | 15 | 11 | 15/26 = 57.69% | 26/89 | 16.85%—87.64% | 63 | 0 | 0 | 0 | 2.48625450 |
| laya_trained_on | 88 | 12 | 15 | 12/27 = 44.44% | 27/89 | 13.48%—83.15% | 61 | 1 | 0 | 0 | 1.61742678 |
| kev_original_off | 89 | 15 | 49 | 15/64 = 23.44% | 64/89 | 16.85%—44.94% | 25 | 0 | 0 | 0 | 0.29981002 |
| kev_original_on | 89 | 22 | 37 | 22/59 = 37.29% | 59/89 | 24.72%—58.43% | 30 | 0 | 0 | 0 | 0.33444347 |
| kev_trained_off | 89 | 28 | 11 | 28/39 = 71.79% | 39/89 | 31.46%—87.64% | 50 | 0 | 0 | 0 | 16.05877165 |
| kev_trained_on | 89 | 37 | 12 | 37/49 = 75.51% | 49/89 | 41.57%—86.52% | 40 | 0 | 0 | 0 | 17.36036278 |

实际执行跨度：2026-11-08T15:48:04.949644+00:00至2026-12-05T10:09:22.737775+00:00，2312477.788131秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。


评分覆盖是已取得有效官方评分的任务数/89；通过率区间把其余位置分别按全部未通过或全部通过计算。

已报告输入559,285,680、输出16,241,946 Token；2,401次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。

Router本地前向另报告输入61,282,754、输出1,574,333 Token；25次决策缺用量。其计算费用按A6000资源计量，美元单价未知。

Provider实际报告缓存读取457,778,617 Token；3054次请求未报告缓存读取；跨模型物理KV共享未知。

教师请求787次，短评实际输入Router 1044次；同一短评可由多次决策消费。

Provider实际额外重试7852次；已记录技术恢复1300次，涉及899个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。

Provider报告输出超过请求额度414次；其中4个额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。

已记录Router输入截断8次，涉及5个位置；原输入及官方结果保留在逐Episode表。


## 已报告Native Effort差异

以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。

| 请求模型 | 请求Effort | 返回Effort | 请求次数 |
|---|---|---|---:|
| gpt-6.1-terra | none | medium | 64 |

## Episode结束事件

按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。

| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |
|---|---:|---:|---:|
| AgentTimeoutError | 46 | 196 | 125 |
| AttributeError | 0 | 0 | 18 |
| HTTPError | 0 | 0 | 12 |
| NO_RECORDED_ERROR | 463 | 312 | 3 |
| NonZeroAgentExitCodeError | 0 | 0 | 185 |
| OutputTokenExceededError | 1 | 37 | 5 |
| ProviderResponseError | 0 | 0 | 65 |
| RemoteDisconnected | 0 | 0 | 2 |
| RuntimeError | 0 | 0 | 6 |
| URLError | 0 | 0 | 4 |
| ValueError | 0 | 0 | 2 |
| VerifierTimeoutError | 0 | 0 | 31 |

## 同题训练、教师与消融对照

评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。

| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |
|---|---|---:|---:|---:|---:|---|
| teacher | laya_original_off → laya_original_on | 15 | 8/9 | 4 | 3/3 | 0.08898859 / 0.11227356 |
| teacher | laya_trained_off → laya_trained_on | 22 | 13/11 | 5 | 3/3 | 0.09012806 / 0.13704358 |
| teacher | kev_original_off → kev_original_on | 53 | 14/19 | 26 | 9/13 | 0.10219006 / 0.10615056 |
| teacher | kev_trained_off → kev_trained_on | 30 | 24/23 | 10 | 10/9 | 0.85185780 / 1.28046038 |
| training | laya_original_off → laya_trained_off | 19 | 12/11 | 6 | 5/4 | 0.07787562 / 0.09658031 |
| training | laya_original_on → laya_trained_on | 16 | 9/7 | 4 | 3/3 | 0.07499469 / 0.12199358 |
| training | kev_original_off → kev_trained_off | 31 | 9/24 | 15 | 5/13 | 0.05303638 / 2.25041760 |
| training | kev_original_on → kev_trained_on | 35 | 17/27 | 16 | 11/14 | 0.06056846 / 2.02804576 |
| native_effort | glm_low → glm_high | 81 | 39/38 | 7 | 6/5 | 0.07848061 / 0.12772149 |
| native_effort | glm_low → glm_max | 81 | 38/37 | 7 | 6/5 | 0.09795085 / 0.15476310 |
| native_effort | glm_high → glm_max | 79 | 36/36 | 5 | 2/3 | 0.10727109 / 0.11103193 |
| native_effort | luna_low → luna_high | 78 | 19/29 | 49 | 12/18 | 0.17254464 / 0.51785652 |
| native_effort | luna_low → luna_max | 73 | 19/32 | 43 | 13/21 | 0.14599932 / 0.98636402 |
| native_effort | luna_low → luna_xhigh | 79 | 21/39 | 46 | 13/25 | 0.18522200 / 0.91183330 |
| native_effort | luna_high → luna_max | 75 | 29/32 | 38 | 17/17 | 0.49124342 / 0.96355860 |
| native_effort | luna_high → luna_xhigh | 77 | 30/38 | 40 | 18/22 | 0.36500196 / 0.80297186 |
| native_effort | luna_max → luna_xhigh | 75 | 33/39 | 34 | 19/20 | 0.70855744 / 0.44511466 |
| fixed_vs_router | glm_low → laya_original_off | 25 | 12/14 | 4 | 3/3 | 0.08251028 / 0.06967313 |
| fixed_vs_router | glm_low → laya_original_on | 23 | 9/11 | 2 | 1/1 | 0.04227675 / 0.03723031 |
| fixed_vs_router | glm_low → laya_trained_off | 25 | 11/14 | 2 | 2/1 | 0.02393492 / 0.03696540 |
| fixed_vs_router | glm_low → laya_trained_on | 26 | 12/12 | 3 | 2/1 | 0.06114758 / 0.07356230 |
| fixed_vs_router | glm_low → kev_original_off | 63 | 33/15 | 11 | 9/4 | 0.14626024 / 0.03521266 |
| fixed_vs_router | glm_low → kev_original_on | 58 | 30/22 | 10 | 9/6 | 0.07300555 / 0.03544120 |
| fixed_vs_router | glm_low → kev_trained_off | 38 | 23/27 | 9 | 8/8 | 0.10311955 / 0.82929500 |
| fixed_vs_router | glm_low → kev_trained_on | 47 | 30/35 | 8 | 7/7 | 0.06059156 / 0.97351780 |
| fixed_vs_router | glm_high → laya_original_off | 25 | 11/15 | 2 | 1/1 | 0.04560641 / 0.05177554 |
| fixed_vs_router | glm_high → laya_original_on | 22 | 9/10 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_trained_off | 25 | 10/15 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_trained_on | 26 | 12/12 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → kev_original_off | 58 | 31/14 | 6 | 4/3 | 0.12076979 / 0.02276144 |
| fixed_vs_router | glm_high → kev_original_on | 54 | 31/20 | 6 | 5/4 | 0.08906678 / 0.01543176 |
| fixed_vs_router | glm_high → kev_trained_off | 36 | 21/26 | 5 | 4/4 | 0.09784089 / 0.28991600 |
| fixed_vs_router | glm_high → kev_trained_on | 45 | 27/34 | 5 | 5/5 | 0.06173599 / 0.60549148 |
| fixed_vs_router | glm_max → laya_original_off | 25 | 9/15 | 4 | 4/3 | 0.08384967 / 0.06967313 |
| fixed_vs_router | glm_max → laya_original_on | 22 | 7/11 | 1 | 1/1 | 0.02156601 / 0.02143155 |
| fixed_vs_router | glm_max → laya_trained_off | 25 | 9/15 | 2 | 2/1 | 0.03714903 / 0.03696540 |
| fixed_vs_router | glm_max → laya_trained_on | 26 | 10/12 | 2 | 2/1 | 0.03714903 / 0.05654096 |
| fixed_vs_router | glm_max → kev_original_off | 60 | 31/14 | 6 | 4/2 | 0.14201656 / 0.02180180 |
| fixed_vs_router | glm_max → kev_original_on | 57 | 30/21 | 5 | 3/3 | 0.10522598 / 0.02181698 |
| fixed_vs_router | glm_max → kev_trained_off | 36 | 23/26 | 6 | 5/5 | 0.14448351 / 0.63669560 |
| fixed_vs_router | glm_max → kev_trained_on | 46 | 26/35 | 3 | 3/3 | 0.06382777 / 0.49597464 |
| fixed_vs_router | luna_low → laya_original_off | 24 | 9/15 | 12 | 6/7 | 0.03243208 / 0.44248961 |
| fixed_vs_router | luna_low → laya_original_on | 21 | 5/10 | 4 | 2/2 | 0.00797138 / 0.06266532 |
| fixed_vs_router | luna_low → laya_trained_off | 24 | 8/14 | 5 | 4/3 | 0.01082580 / 0.05293034 |
| fixed_vs_router | luna_low → laya_trained_on | 25 | 7/12 | 6 | 3/2 | 0.01571662 / 0.11392771 |
| fixed_vs_router | luna_low → kev_original_off | 61 | 15/15 | 22 | 8/8 | 0.07583102 / 0.06902598 |
| fixed_vs_router | luna_low → kev_original_on | 57 | 18/22 | 22 | 10/11 | 0.06906762 / 0.08300322 |
| fixed_vs_router | luna_low → kev_trained_off | 37 | 13/27 | 14 | 7/12 | 0.05979764 / 1.97525480 |
| fixed_vs_router | luna_low → kev_trained_on | 44 | 16/34 | 17 | 8/13 | 0.05689620 / 3.15519598 |
| fixed_vs_router | luna_high → laya_original_off | 24 | 9/14 | 10 | 4/5 | 0.12469106 / 0.38657275 |
| fixed_vs_router | luna_high → laya_original_on | 21 | 4/10 | 4 | 2/2 | 0.01932024 / 0.06266532 |
| fixed_vs_router | luna_high → laya_trained_off | 24 | 8/13 | 4 | 2/2 | 0.03764212 / 0.04647809 |
| fixed_vs_router | luna_high → laya_trained_on | 25 | 8/11 | 5 | 2/2 | 0.04511198 / 0.11079283 |
| fixed_vs_router | luna_high → kev_original_off | 61 | 24/14 | 21 | 9/5 | 0.30253242 / 0.08257594 |
| fixed_vs_router | luna_high → kev_original_on | 55 | 24/20 | 19 | 11/8 | 0.23844316 / 0.07792514 |
| fixed_vs_router | luna_high → kev_trained_off | 37 | 19/27 | 11 | 6/9 | 0.10162792 / 1.58912260 |
| fixed_vs_router | luna_high → kev_trained_on | 45 | 25/34 | 13 | 9/10 | 0.07672674 / 2.51532482 |
| fixed_vs_router | luna_max → laya_original_off | 25 | 11/15 | 9 | 5/6 | 0.18129546 / 0.41909386 |
| fixed_vs_router | luna_max → laya_original_on | 22 | 6/11 | 5 | 3/3 | 0.06183796 / 0.09478659 |
| fixed_vs_router | luna_max → laya_trained_off | 24 | 10/14 | 5 | 3/4 | 0.06362074 / 0.11767808 |
| fixed_vs_router | luna_max → laya_trained_on | 24 | 10/11 | 6 | 3/3 | 0.07671818 / 0.13553430 |
| fixed_vs_router | luna_max → kev_original_off | 59 | 27/15 | 19 | 8/7 | 0.42998204 / 0.07905854 |
| fixed_vs_router | luna_max → kev_original_on | 53 | 26/19 | 20 | 10/9 | 0.40863274 / 0.08085204 |
| fixed_vs_router | luna_max → kev_trained_off | 36 | 17/26 | 15 | 8/13 | 0.23166994 / 1.75269620 |
| fixed_vs_router | luna_max → kev_trained_on | 44 | 24/33 | 14 | 8/11 | 0.26223926 / 2.81822356 |
| fixed_vs_router | terra_high → laya_original_off | 25 | 18/15 | 12 | 8/7 | 0.78324100 / 0.48270027 |
| fixed_vs_router | terra_high → laya_original_on | 22 | 11/11 | 5 | 2/2 | 0.37004280 / 0.11574295 |
| fixed_vs_router | terra_high → laya_trained_off | 24 | 16/14 | 5 | 3/4 | 0.14982960 / 0.08048036 |
| fixed_vs_router | terra_high → laya_trained_on | 25 | 16/12 | 5 | 3/2 | 0.11418460 / 0.09226221 |
| fixed_vs_router | terra_high → kev_original_off | 61 | 42/15 | 22 | 14/7 | 1.09192400 / 0.08547648 |
| fixed_vs_router | terra_high → kev_original_on | 57 | 41/22 | 21 | 16/11 | 1.14606100 / 0.09215484 |
| fixed_vs_router | terra_high → kev_trained_off | 35 | 26/27 | 14 | 10/11 | 0.87902700 / 1.85039540 |
| fixed_vs_router | terra_high → kev_trained_on | 44 | 33/35 | 17 | 13/13 | 0.57745380 / 2.82544302 |
| fixed_vs_router | luna_xhigh → laya_original_off | 25 | 12/15 | 8 | 5/5 | 0.15748028 / 0.39757596 |
| fixed_vs_router | luna_xhigh → laya_original_on | 22 | 10/11 | 4 | 2/2 | 0.02107010 / 0.06266532 |
| fixed_vs_router | luna_xhigh → laya_trained_off | 25 | 13/14 | 4 | 3/4 | 0.03389394 / 0.06075204 |
| fixed_vs_router | luna_xhigh → laya_trained_on | 25 | 12/12 | 4 | 2/2 | 0.02581834 / 0.08185637 |
| fixed_vs_router | luna_xhigh → kev_original_off | 62 | 32/15 | 14 | 7/4 | 0.19342548 / 0.04301168 |
| fixed_vs_router | luna_xhigh → kev_original_on | 58 | 32/22 | 20 | 10/9 | 0.24784766 / 0.08309304 |
| fixed_vs_router | luna_xhigh → kev_trained_off | 37 | 20/27 | 10 | 6/9 | 0.10031274 / 1.20090980 |
| fixed_vs_router | luna_xhigh → kev_trained_on | 45 | 30/35 | 13 | 9/10 | 0.14561796 / 2.33262736 |

## 实际Router动作

以下登记实际选中模型及请求Native Effort；Model-only组固定档位、只选择模型。教师短评输入Router，不直接写入执行模型消息。

- laya_original_off: `{"glm-5.3-flash:high": 461, "gpt-6.1-terra:high": 287, "gpt-6-luna:high": 91}`
- laya_original_on: `{"glm-5.3-flash:high": 472, "gpt-6-luna:high": 76, "gpt-6.1-terra:high": 339}`
- laya_trained_off: `{"glm-5.3-flash:high": 573, "gpt-6.1-terra:high": 351, "gpt-6-luna:high": 95}`
- laya_trained_on: `{"glm-5.3-flash:high": 533, "gpt-6.1-terra:high": 249, "gpt-6-luna:high": 71}`
- kev_original_off: `{"gpt-6-luna:low": 907}`
- kev_original_on: `{"gpt-6-luna:low": 858}`
- kev_trained_off: `{"gpt-6.1-terra:max": 1301, "gpt-6.1-terra:medium": 48, "gpt-6.1-terra:low": 188, "gpt-6.1-terra:none": 38, "gpt-6.1-terra:high": 10}`
- kev_trained_on: `{"gpt-6.1-terra:max": 1351, "gpt-6.1-terra:low": 244, "gpt-6.1-terra:none": 27, "gpt-6.1-terra:medium": 28, "gpt-6.1-terra:high": 14}`
