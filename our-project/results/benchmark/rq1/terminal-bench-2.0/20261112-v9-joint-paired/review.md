# Terminal-Bench 2.0 · Joint selection paired continuation

官方版本：69671fbaac6d67a7ef0dfec016cc38a64ef7a77c；源码：3216c5e944f9cccc0f642e1e8cbcf83ff79548c4。

**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**

共957个任务/策略/seed位置；已结束957，运行中0，未开始0，渠道档位不可用0。有效官方任务评分1/0为311/213，缺有效评分 432，原Verifier依赖失败1位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。

已保存原Harbor Trial 1271次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。

已知模型参考费$30.64600000、教师$0.11043580，合计$30.75643580；1537次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。

费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。

Harbor命令累计墙钟729221.739515秒，内含官方Trial累计723641.898150秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。

按逐题表：87/87题已有结束记录；87题已结束全部3个固定/简单策略；87题已结束全部11个策略。

GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。

本批87题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。

| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | 87题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| glm_low | 87 | 42 | 36 | 42/78 = 53.85% | 78/87 | 48.28%—58.62% | 9 | 0 | 0 | 0 | 4.67163201 |
| luna_high | 87 | 38 | 48 | 38/86 = 44.19% | 86/87 | 43.68%—44.83% | 1 | 0 | 0 | 0 | 1.36614357 |
| terra_high | 87 | 63 | 23 | 63/86 = 73.26% | 86/87 | 72.41%—73.56% | 1 | 0 | 0 | 0 | 11.83327640 |
| laya_original_off | 87 | 8 | 4 | 8/12 = 66.67% | 12/87 | 9.20%—95.40% | 75 | 0 | 0 | 0 | 0.54324500 |
| laya_original_on | 87 | 5 | 7 | 5/12 = 41.67% | 12/87 | 5.75%—91.95% | 75 | 0 | 0 | 0 | 0.38277862 |
| laya_trained_off | 87 | 10 | 6 | 10/16 = 62.50% | 16/87 | 11.49%—93.10% | 70 | 0 | 0 | 0 | 0.81829947 |
| laya_trained_on | 87 | 8 | 4 | 8/12 = 66.67% | 12/87 | 9.20%—95.40% | 75 | 0 | 0 | 0 | 0.50640742 |
| kev_original_off | 87 | 18 | 17 | 18/35 = 51.43% | 35/87 | 20.69%—80.46% | 52 | 0 | 0 | 0 | 0.25577557 |
| kev_original_on | 87 | 15 | 19 | 15/34 = 44.12% | 34/87 | 17.24%—78.16% | 53 | 0 | 0 | 0 | 0.25494153 |
| kev_trained_off | 87 | 55 | 22 | 55/77 = 71.43% | 77/87 | 63.22%—74.71% | 10 | 0 | 0 | 0 | 4.83091346 |
| kev_trained_on | 87 | 49 | 27 | 49/76 = 64.47% | 76/87 | 56.32%—68.97% | 11 | 0 | 0 | 0 | 5.29302275 |

实际执行跨度：2026-11-14T11:29:06.657325+00:00至2026-12-12T00:40:41.271395+00:00，2380294.614070秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。


评分覆盖是已取得有效官方评分的任务数/87；通过率区间把其余位置分别按全部未通过或全部通过计算。

已报告输入219,640,243、输出4,520,383 Token；1,536次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。

Router本地前向另报告输入32,061,185、输出968,310 Token；32次决策缺用量。其计算费用按A6000资源计量，美元单价未知。

Provider实际报告缓存读取185,051,054 Token；1998次请求未报告缓存读取；跨模型物理KV共享未知。

教师请求389次，短评实际输入Router 294次；同一短评可由多次决策消费。

Provider实际额外重试4189次；已记录技术恢复314次，涉及242个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。

Provider报告输出超过请求额度66次；其中6个额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。

已记录Router输入截断0次，涉及0个位置；原输入及官方结果保留在逐Episode表。


## 已报告Native Effort差异

以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。

| 请求模型 | 请求Effort | 返回Effort | 请求次数 |
|---|---|---|---:|

## Episode结束事件

按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。

| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |
|---|---:|---:|---:|
| AgentTimeoutError | 10 | 48 | 17 |
| NO_RECORDED_ERROR | 301 | 155 | 0 |
| NonZeroAgentExitCodeError | 0 | 0 | 405 |
| OutputTokenExceededError | 0 | 10 | 6 |
| RuntimeError | 0 | 0 | 1 |
| VerifierTimeoutError | 0 | 0 | 4 |

## 同题训练、教师与消融对照

评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。

| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |
|---|---|---:|---:|---:|---:|---|
| teacher | laya_original_off → laya_original_on | 9 | 6/6 | 4 | 3/3 | 0.06637100 / 0.05675845 |
| teacher | laya_trained_off → laya_trained_on | 13 | 9/10 | 4 | 2/2 | 0.03983676 / 0.03845006 |
| teacher | kev_original_off → kev_original_on | 31 | 16/14 | 11 | 5/4 | 0.05562540 / 0.06082787 |
| teacher | kev_trained_off → kev_trained_on | 74 | 55/50 | 16 | 15/15 | 0.77648032 / 0.67823773 |
| training | laya_original_off → laya_trained_off | 12 | 8/9 | 6 | 3/3 | 0.20870870 / 0.41563877 |
| training | laya_original_on → laya_trained_on | 10 | 5/8 | 3 | 2/2 | 0.03557600 / 0.02686372 |
| training | kev_original_off → kev_trained_off | 36 | 19/26 | 29 | 16/22 | 0.16901328 / 1.45753554 |
| training | kev_original_on → kev_trained_on | 35 | 16/27 | 6 | 2/5 | 0.03270502 / 0.27562508 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_low | 8 | 6/4 | 4 | 3/3 | 0.08012812 / 0.00879212 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_high | 8 | 5/5 | 3 | 3/3 | 0.06417300 / 0.00597012 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_max | 9 | 7/7 | 1 | 1/1 | 0.02697344 / 0.01794657 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_low | 8 | 4/3 | 4 | 3/3 | 0.05698720 / 0.02429480 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_high | 9 | 4/2 | 4 | 3/2 | 0.05698720 / 0.01642984 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_max | 8 | 4/3 | 2 | 1/2 | 0.02137165 / 0.04565129 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_low | 9 | 5/3 | 3 | 2/1 | 0.02535785 / 0.01546241 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_high | 11 | 7/8 | 2 | 2/2 | 0.02294415 / 0.00814146 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_max | 15 | 10/10 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_low | 11 | 8/6 | 1 | 1/1 | 0.00779292 / 0.00143242 |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_high | 9 | 7/5 | 1 | 1/1 | 0.00779292 / 0.00259735 |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_max | 9 | 7/4 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_low | 32 | 17/10 | 17 | 10/6 | 0.09329511 / 0.06284519 |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_high | 31 | 17/16 | 15 | 9/9 | 0.08127899 / 0.08385786 |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_max | 28 | 17/17 | 12 | 8/8 | 0.06797543 / 0.13408764 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_low | 30 | 15/12 | 5 | 4/4 | 0.01823818 / 0.01475376 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_high | 31 | 14/18 | 6 | 4/5 | 0.02812776 / 0.02967738 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_max | 31 | 14/18 | 7 | 4/6 | 0.02938436 / 0.04844750 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_low | 76 | 54/55 | 37 | 27/24 | 2.20390060 / 2.52788940 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_high | 74 | 54/53 | 32 | 26/21 | 1.95579145 / 2.97997250 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_max | 65 | 50/44 | 19 | 17/13 | 1.16669792 / 3.85532450 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_low | 75 | 48/53 | 4 | 4/4 | 0.19970436 / 0.21537290 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_high | 69 | 44/53 | 7 | 7/7 | 0.32928409 / 0.26736980 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_max | 61 | 42/44 | 4 | 4/4 | 0.12497160 / 0.62623110 |
| fixed_vs_router | glm_low → laya_original_off | 14 | 10/10 | 5 | 3/2 | 0.31519932 / 0.16269242 |
| fixed_vs_router | glm_low → laya_original_on | 13 | 7/7 | 2 | 2/1 | 0.04716016 / 0.02114290 |
| fixed_vs_router | glm_low → laya_trained_off | 17 | 9/12 | 5 | 2/1 | 0.33809394 / 0.40776769 |
| fixed_vs_router | glm_low → laya_trained_on | 13 | 8/9 | 3 | 2/1 | 0.04972247 / 0.01935517 |
| fixed_vs_router | glm_low → kev_original_off | 36 | 20/19 | 23 | 16/14 | 0.49575925 / 0.12594821 |
| fixed_vs_router | glm_low → kev_original_on | 34 | 20/15 | 9 | 6/3 | 0.06955167 / 0.05048735 |
| fixed_vs_router | glm_low → kev_trained_off | 72 | 41/55 | 43 | 29/36 | 1.20124900 / 2.33187876 |
| fixed_vs_router | glm_low → kev_trained_on | 72 | 41/50 | 12 | 9/11 | 0.11308232 / 0.49789643 |
| fixed_vs_router | glm_low → laya_original_off_model_only_low | 42 | 24/16 | 15 | 13/8 | 0.12048501 / 0.05534284 |
| fixed_vs_router | glm_low → laya_original_off_model_only_high | 44 | 25/26 | 14 | 14/12 | 0.10948467 / 0.15155643 |
| fixed_vs_router | glm_low → laya_original_off_model_only_max | 47 | 27/29 | 11 | 11/10 | 0.06112457 / 0.24459076 |
| fixed_vs_router | glm_low → laya_original_on_model_only_low | 41 | 25/17 | 10 | 8/9 | 0.10072038 / 0.04867473 |
| fixed_vs_router | glm_low → laya_original_on_model_only_high | 44 | 26/23 | 12 | 11/10 | 0.12788904 / 0.08004478 |
| fixed_vs_router | glm_low → laya_original_on_model_only_max | 44 | 26/20 | 9 | 8/6 | 0.08670468 / 0.20727087 |
| fixed_vs_router | glm_low → laya_trained_off_model_only_low | 44 | 27/13 | 13 | 12/6 | 0.14836450 / 0.06633588 |
| fixed_vs_router | glm_low → laya_trained_off_model_only_high | 45 | 27/25 | 13 | 11/9 | 0.18530743 / 0.35224659 |
| fixed_vs_router | glm_low → laya_trained_off_model_only_max | 49 | 28/28 | 11 | 9/8 | 0.09527452 / 0.17753246 |
| fixed_vs_router | glm_low → laya_trained_on_model_only_low | 44 | 27/17 | 14 | 13/8 | 0.11066502 / 0.05088584 |
| fixed_vs_router | glm_low → laya_trained_on_model_only_high | 41 | 26/22 | 11 | 10/8 | 0.08823407 / 0.04314608 |
| fixed_vs_router | glm_low → laya_trained_on_model_only_max | 44 | 24/25 | 8 | 8/6 | 0.06277511 / 0.13119777 |
| fixed_vs_router | glm_low → kev_original_off_model_only_low | 53 | 31/15 | 19 | 17/8 | 0.20162747 / 0.09885136 |
| fixed_vs_router | glm_low → kev_original_off_model_only_high | 52 | 32/28 | 18 | 16/14 | 0.18398479 / 0.13679858 |
| fixed_vs_router | glm_low → kev_original_off_model_only_max | 42 | 29/25 | 13 | 12/9 | 0.14197535 / 0.13016612 |
| fixed_vs_router | glm_low → kev_original_on_model_only_low | 54 | 34/18 | 15 | 14/9 | 0.15455554 / 0.04115970 |
| fixed_vs_router | glm_low → kev_original_on_model_only_high | 55 | 34/32 | 12 | 11/9 | 0.11412703 / 0.07390806 |
| fixed_vs_router | glm_low → kev_original_on_model_only_max | 47 | 32/30 | 16 | 14/13 | 0.14669710 / 0.13564124 |
| fixed_vs_router | glm_low → kev_trained_off_model_only_low | 76 | 40/55 | 34 | 21/25 | 1.17869922 / 2.14096540 |
| fixed_vs_router | glm_low → kev_trained_off_model_only_high | 73 | 40/53 | 32 | 20/22 | 1.18006932 / 2.97028600 |
| fixed_vs_router | glm_low → kev_trained_off_model_only_max | 67 | 39/45 | 22 | 15/17 | 0.58272252 / 3.81880390 |
| fixed_vs_router | glm_low → kev_trained_on_model_only_low | 76 | 40/52 | 12 | 9/11 | 0.21678749 / 0.50903010 |
| fixed_vs_router | glm_low → kev_trained_on_model_only_high | 70 | 36/53 | 14 | 11/13 | 0.23390914 / 0.68232840 |
| fixed_vs_router | glm_low → kev_trained_on_model_only_max | 63 | 35/44 | 9 | 8/8 | 0.08354726 / 1.29433656 |
| fixed_vs_router | luna_high → laya_original_off | 14 | 8/10 | 4 | 4/4 | 0.01714934 / 0.13041374 |
| fixed_vs_router | luna_high → laya_original_on | 14 | 6/7 | 3 | 3/3 | 0.01446218 / 0.05456046 |
| fixed_vs_router | luna_high → laya_trained_off | 18 | 9/12 | 3 | 3/3 | 0.01527660 / 0.08073256 |
| fixed_vs_router | luna_high → laya_trained_on | 14 | 6/10 | 2 | 2/2 | 0.01336268 / 0.02466572 |
| fixed_vs_router | luna_high → kev_original_off | 37 | 18/19 | 6 | 2/3 | 0.04733176 / 0.02944585 |
| fixed_vs_router | luna_high → kev_original_on | 36 | 19/16 | 4 | 3/1 | 0.02462592 / 0.01273415 |
| fixed_vs_router | luna_high → kev_trained_off | 79 | 38/57 | 10 | 5/7 | 0.06896672 / 0.36716258 |
| fixed_vs_router | luna_high → kev_trained_on | 78 | 36/51 | 4 | 4/4 | 0.01818568 / 0.06419144 |
| fixed_vs_router | luna_high → laya_original_off_model_only_low | 44 | 23/16 | 3 | 3/3 | 0.01446218 / 0.00368824 |
| fixed_vs_router | luna_high → laya_original_off_model_only_high | 46 | 26/28 | 3 | 3/3 | 0.01446218 / 0.00597012 |
| fixed_vs_router | luna_high → laya_original_off_model_only_max | 50 | 29/29 | 1 | 1/1 | 0.01148994 / 0.01794657 |
| fixed_vs_router | luna_high → laya_original_on_model_only_low | 42 | 24/17 | 3 | 3/3 | 0.01446218 / 0.00554765 |
| fixed_vs_router | luna_high → laya_original_on_model_only_high | 48 | 24/24 | 3 | 3/2 | 0.01446218 / 0.01072316 |
| fixed_vs_router | luna_high → laya_original_on_model_only_max | 47 | 25/21 | 1 | 1/1 | 0.00187274 / 0.01134179 |
| fixed_vs_router | luna_high → laya_trained_off_model_only_low | 48 | 27/13 | 3 | 3/2 | 0.01446218 / 0.00355368 |
| fixed_vs_router | luna_high → laya_trained_off_model_only_high | 49 | 25/28 | 2 | 2/2 | 0.01258944 / 0.00814146 |
| fixed_vs_router | luna_high → laya_trained_off_model_only_max | 51 | 26/29 | 1 | 1/1 | 0.00187274 / 0.01194385 |
| fixed_vs_router | luna_high → laya_trained_on_model_only_low | 47 | 23/18 | 2 | 2/1 | 0.00297224 / 0.00241099 |
| fixed_vs_router | luna_high → laya_trained_on_model_only_high | 44 | 24/23 | 2 | 2/2 | 0.00297224 / 0.00377197 |
| fixed_vs_router | luna_high → laya_trained_on_model_only_max | 45 | 28/25 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_original_off_model_only_low | 58 | 30/16 | 3 | 3/3 | 0.00565940 / 0.00689281 |
| fixed_vs_router | luna_high → kev_original_off_model_only_high | 57 | 28/29 | 3 | 3/3 | 0.00565940 / 0.00857048 |
| fixed_vs_router | luna_high → kev_original_off_model_only_max | 43 | 24/25 | 1 | 1/1 | 0.00187274 / 0.00180800 |
| fixed_vs_router | luna_high → kev_original_on_model_only_low | 58 | 29/18 | 1 | 1/1 | 0.00187274 / 0.00171380 |
| fixed_vs_router | luna_high → kev_original_on_model_only_high | 58 | 28/32 | 1 | 1/1 | 0.00187274 / 0.00348850 |
| fixed_vs_router | luna_high → kev_original_on_model_only_max | 51 | 28/32 | 3 | 3/2 | 0.01446218 / 0.01173330 |
| fixed_vs_router | luna_high → kev_trained_off_model_only_low | 84 | 39/60 | 3 | 3/3 | 0.01446218 / 0.05154140 |
| fixed_vs_router | luna_high → kev_trained_off_model_only_high | 81 | 38/58 | 3 | 3/2 | 0.01446218 / 0.05637600 |
| fixed_vs_router | luna_high → kev_trained_off_model_only_max | 73 | 38/49 | 3 | 3/3 | 0.01446218 / 0.30960480 |
| fixed_vs_router | luna_high → kev_trained_on_model_only_low | 84 | 39/57 | 1 | 1/1 | 0.00187274 / 0.03532380 |
| fixed_vs_router | luna_high → kev_trained_on_model_only_high | 77 | 37/58 | 3 | 3/3 | 0.01446218 / 0.06776670 |
| fixed_vs_router | luna_high → kev_trained_on_model_only_max | 69 | 36/48 | 2 | 2/2 | 0.01336268 / 0.30910010 |
| fixed_vs_router | terra_high → laya_original_off | 14 | 10/10 | 4 | 3/4 | 0.16575620 / 0.13041374 |
| fixed_vs_router | terra_high → laya_original_on | 14 | 8/7 | 3 | 2/3 | 0.13450240 / 0.05456046 |
| fixed_vs_router | terra_high → laya_trained_off | 18 | 11/12 | 4 | 2/3 | 0.17390680 / 0.09580563 |
| fixed_vs_router | terra_high → laya_trained_on | 14 | 9/10 | 2 | 2/2 | 0.09478440 / 0.02466572 |
| fixed_vs_router | terra_high → kev_original_off | 37 | 25/19 | 20 | 15/12 | 1.71910100 / 0.10990693 |
| fixed_vs_router | terra_high → kev_original_on | 36 | 26/16 | 9 | 7/2 | 0.46660920 / 0.04211503 |
| fixed_vs_router | terra_high → kev_trained_off | 79 | 59/57 | 41 | 32/31 | 3.00375820 / 2.29393258 |
| fixed_vs_router | terra_high → kev_trained_on | 78 | 58/51 | 13 | 10/12 | 0.66456900 / 0.49462101 |
| fixed_vs_router | terra_high → laya_original_off_model_only_low | 44 | 33/16 | 14 | 13/8 | 1.04585300 / 0.04779351 |
| fixed_vs_router | terra_high → laya_original_off_model_only_high | 46 | 34/28 | 14 | 13/12 | 0.78581600 / 0.14788498 |
| fixed_vs_router | terra_high → laya_original_off_model_only_max | 50 | 39/29 | 9 | 9/8 | 0.49252440 / 0.20525116 |
| fixed_vs_router | terra_high → laya_original_on_model_only_low | 42 | 33/17 | 11 | 10/10 | 0.91177480 / 0.04976566 |
| fixed_vs_router | terra_high → laya_original_on_model_only_high | 48 | 36/24 | 12 | 11/9 | 0.84563560 / 0.08313901 |
| fixed_vs_router | terra_high → laya_original_on_model_only_max | 47 | 34/21 | 9 | 8/5 | 1.15485300 / 0.23135221 |
| fixed_vs_router | terra_high → laya_trained_off_model_only_low | 48 | 36/13 | 14 | 13/6 | 1.03596600 / 0.06577535 |
| fixed_vs_router | terra_high → laya_trained_off_model_only_high | 49 | 36/28 | 13 | 12/10 | 0.96069600 / 0.16472858 |
| fixed_vs_router | terra_high → laya_trained_off_model_only_max | 51 | 37/29 | 8 | 8/6 | 0.56663060 / 0.12141666 |
| fixed_vs_router | terra_high → laya_trained_on_model_only_low | 47 | 34/18 | 14 | 12/6 | 1.45456840 / 0.09184631 |
| fixed_vs_router | terra_high → laya_trained_on_model_only_high | 44 | 33/23 | 11 | 10/8 | 0.76604340 / 0.04221460 |
| fixed_vs_router | terra_high → laya_trained_on_model_only_max | 45 | 34/25 | 8 | 7/6 | 1.09001120 / 0.16772572 |
| fixed_vs_router | terra_high → kev_original_off_model_only_low | 58 | 41/16 | 18 | 15/7 | 1.82013180 / 0.09588772 |
| fixed_vs_router | terra_high → kev_original_off_model_only_high | 57 | 41/29 | 17 | 14/13 | 1.79134080 / 0.14534996 |
| fixed_vs_router | terra_high → kev_original_off_model_only_max | 43 | 33/25 | 11 | 10/7 | 1.41500920 / 0.13488274 |
| fixed_vs_router | terra_high → kev_original_on_model_only_low | 58 | 43/18 | 14 | 12/7 | 1.67018820 / 0.04644650 |
| fixed_vs_router | terra_high → kev_original_on_model_only_high | 58 | 42/32 | 11 | 9/8 | 1.35389240 / 0.13928944 |
| fixed_vs_router | terra_high → kev_original_on_model_only_max | 51 | 40/32 | 15 | 13/11 | 1.57049720 / 0.12311584 |
| fixed_vs_router | terra_high → kev_trained_off_model_only_low | 84 | 62/60 | 30 | 25/25 | 2.24148380 / 1.66023920 |
| fixed_vs_router | terra_high → kev_trained_off_model_only_high | 81 | 60/58 | 26 | 22/19 | 2.09113820 / 1.64184940 |
| fixed_vs_router | terra_high → kev_trained_off_model_only_max | 73 | 57/49 | 21 | 17/16 | 1.86411660 / 3.16892790 |
| fixed_vs_router | terra_high → kev_trained_on_model_only_low | 84 | 62/57 | 12 | 11/11 | 1.37450900 / 0.61106270 |
| fixed_vs_router | terra_high → kev_trained_on_model_only_high | 77 | 58/58 | 15 | 14/15 | 1.03117900 / 0.67982400 |
| fixed_vs_router | terra_high → kev_trained_on_model_only_max | 69 | 54/48 | 11 | 11/10 | 0.75399080 / 1.48863806 |
| fixed_vs_router | glm_high → laya_original_off | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00907836 |
| fixed_vs_router | glm_high → laya_original_on | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.01894490 |
| fixed_vs_router | glm_high → laya_trained_off | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_trained_on | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00779292 |
| fixed_vs_router | glm_high → kev_original_off | 2 | 2/1 | 1 | 1/1 | 0.02341415 / 0.00152466 |
| fixed_vs_router | glm_high → kev_original_on | 2 | 2/1 | 1 | 1/1 | 0.02341415 / 0.00174950 |
| fixed_vs_router | glm_high → kev_trained_off | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.01547080 |
| fixed_vs_router | glm_high → kev_trained_on | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.01004740 |
| fixed_vs_router | glm_high → laya_original_off_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00138287 |
| fixed_vs_router | glm_high → laya_original_off_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00255135 |
| fixed_vs_router | glm_high → laya_original_off_model_only_max | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_original_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00262470 |
| fixed_vs_router | glm_high → laya_original_on_model_only_high | 2 | 2/1 | 1 | 1/1 | 0.02341415 / 0.00166075 |
| fixed_vs_router | glm_high → laya_original_on_model_only_max | 2 | 2/1 | 1 | 1/1 | 0.02341415 / 0.01134179 |
| fixed_vs_router | glm_high → laya_trained_off_model_only_low | 2 | 2/1 | 1 | 1/1 | 0.02341415 / 0.00127141 |
| fixed_vs_router | glm_high → laya_trained_off_model_only_high | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_trained_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.01194385 |
| fixed_vs_router | glm_high → laya_trained_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00143242 |
| fixed_vs_router | glm_high → laya_trained_on_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00259735 |
| fixed_vs_router | glm_high → laya_trained_on_model_only_max | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → kev_original_off_model_only_low | 2 | 2/1 | 1 | 1/1 | 0.02341415 / 0.00150591 |
| fixed_vs_router | glm_high → kev_original_off_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00186484 |
| fixed_vs_router | glm_high → kev_original_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00180800 |
| fixed_vs_router | glm_high → kev_original_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00171380 |
| fixed_vs_router | glm_high → kev_original_on_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00348850 |
| fixed_vs_router | glm_high → kev_original_on_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.00410170 |
| fixed_vs_router | glm_high → kev_trained_off_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.01318740 |
| fixed_vs_router | glm_high → kev_trained_off_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.01590660 |
| fixed_vs_router | glm_high → kev_trained_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.12910040 |
| fixed_vs_router | glm_high → kev_trained_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.03532380 |
| fixed_vs_router | glm_high → kev_trained_on_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.03429790 |
| fixed_vs_router | glm_high → kev_trained_on_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.02341415 / 0.21456160 |
| fixed_vs_router | glm_max → laya_original_off | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_on | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_off | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_on | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_off | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_on | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_off | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_on | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_off_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_off_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_off_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_on_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_on_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_original_on_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_off_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_off_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_off_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_on_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_on_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → laya_trained_on_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_off_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_off_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_off_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_on_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_on_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_original_on_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_off_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_off_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_off_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_on_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_on_model_only_high | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_max → kev_trained_on_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_low → laya_original_off | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.03605180 |
| fixed_vs_router | luna_low → laya_original_on | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.03337800 |
| fixed_vs_router | luna_low → laya_trained_off | 2 | 1/2 | 1 | 0/1 | 0.00459038 / 0.01114295 |
| fixed_vs_router | luna_low → laya_trained_on | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.02466572 |
| fixed_vs_router | luna_low → kev_original_off | 2 | 1/1 | 1 | 1/1 | 0.00125526 / 0.00152466 |
| fixed_vs_router | luna_low → kev_original_on | 2 | 1/1 | 2 | 1/1 | 0.00584564 / 0.00300610 |
| fixed_vs_router | luna_low → kev_trained_off | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.02944120 |
| fixed_vs_router | luna_low → kev_trained_on | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.03183710 |
| fixed_vs_router | luna_low → laya_original_off_model_only_low | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.00242127 |
| fixed_vs_router | luna_low → laya_original_off_model_only_high | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.00463366 |
| fixed_vs_router | luna_low → laya_original_off_model_only_max | 2 | 1/2 | 1 | 0/1 | 0.00459038 / 0.01794657 |
| fixed_vs_router | luna_low → laya_original_on_model_only_low | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.00432028 |
| fixed_vs_router | luna_low → laya_original_on_model_only_high | 2 | 1/1 | 2 | 1/1 | 0.00584564 / 0.00884055 |
| fixed_vs_router | luna_low → laya_original_on_model_only_max | 2 | 1/1 | 1 | 1/1 | 0.00125526 / 0.01134179 |
| fixed_vs_router | luna_low → laya_trained_off_model_only_low | 2 | 1/1 | 2 | 1/1 | 0.00584564 / 0.00234565 |
| fixed_vs_router | luna_low → laya_trained_off_model_only_high | 2 | 1/2 | 1 | 0/1 | 0.00459038 / 0.00624260 |
| fixed_vs_router | luna_low → laya_trained_off_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.01194385 |
| fixed_vs_router | luna_low → laya_trained_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00143242 |
| fixed_vs_router | luna_low → laya_trained_on_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00259735 |
| fixed_vs_router | luna_low → laya_trained_on_model_only_max | 2 | 1/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_low → kev_original_off_model_only_low | 2 | 1/1 | 1 | 1/1 | 0.00125526 / 0.00150591 |
| fixed_vs_router | luna_low → kev_original_off_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00186484 |
| fixed_vs_router | luna_low → kev_original_off_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00180800 |
| fixed_vs_router | luna_low → kev_original_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00171380 |
| fixed_vs_router | luna_low → kev_original_on_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00348850 |
| fixed_vs_router | luna_low → kev_original_on_model_only_max | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.00905588 |
| fixed_vs_router | luna_low → kev_trained_off_model_only_low | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.03871960 |
| fixed_vs_router | luna_low → kev_trained_off_model_only_high | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.04624140 |
| fixed_vs_router | luna_low → kev_trained_off_model_only_max | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.26640480 |
| fixed_vs_router | luna_low → kev_trained_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.03532380 |
| fixed_vs_router | luna_low → kev_trained_on_model_only_high | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.05734710 |
| fixed_vs_router | luna_low → kev_trained_on_model_only_max | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.30910010 |
| fixed_vs_router | luna_max → laya_original_off | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.03605180 |
| fixed_vs_router | luna_max → laya_original_on | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.03337800 |
| fixed_vs_router | luna_max → laya_trained_off | 2 | 2/2 | 1 | 1/1 | 0.02706230 / 0.01114295 |
| fixed_vs_router | luna_max → laya_trained_on | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.02466572 |
| fixed_vs_router | luna_max → kev_original_off | 2 | 2/1 | 1 | 1/1 | 0.00526954 / 0.00152466 |
| fixed_vs_router | luna_max → kev_original_on | 2 | 2/1 | 2 | 2/1 | 0.03233184 / 0.00300610 |
| fixed_vs_router | luna_max → kev_trained_off | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.02944120 |
| fixed_vs_router | luna_max → kev_trained_on | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.03183710 |
| fixed_vs_router | luna_max → laya_original_off_model_only_low | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.00242127 |
| fixed_vs_router | luna_max → laya_original_off_model_only_high | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.00463366 |
| fixed_vs_router | luna_max → laya_original_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.02706230 / 0.01794657 |
| fixed_vs_router | luna_max → laya_original_on_model_only_low | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.00432028 |
| fixed_vs_router | luna_max → laya_original_on_model_only_high | 2 | 2/1 | 2 | 2/1 | 0.03233184 / 0.00884055 |
| fixed_vs_router | luna_max → laya_original_on_model_only_max | 2 | 2/1 | 1 | 1/1 | 0.00526954 / 0.01134179 |
| fixed_vs_router | luna_max → laya_trained_off_model_only_low | 2 | 2/1 | 2 | 2/1 | 0.03233184 / 0.00234565 |
| fixed_vs_router | luna_max → laya_trained_off_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02706230 / 0.00624260 |
| fixed_vs_router | luna_max → laya_trained_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.01194385 |
| fixed_vs_router | luna_max → laya_trained_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00143242 |
| fixed_vs_router | luna_max → laya_trained_on_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00259735 |
| fixed_vs_router | luna_max → laya_trained_on_model_only_max | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_max → kev_original_off_model_only_low | 2 | 2/1 | 1 | 1/1 | 0.00526954 / 0.00150591 |
| fixed_vs_router | luna_max → kev_original_off_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00186484 |
| fixed_vs_router | luna_max → kev_original_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00180800 |
| fixed_vs_router | luna_max → kev_original_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00171380 |
| fixed_vs_router | luna_max → kev_original_on_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00348850 |
| fixed_vs_router | luna_max → kev_original_on_model_only_max | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.00905588 |
| fixed_vs_router | luna_max → kev_trained_off_model_only_low | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.03871960 |
| fixed_vs_router | luna_max → kev_trained_off_model_only_high | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.04624140 |
| fixed_vs_router | luna_max → kev_trained_off_model_only_max | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.26640480 |
| fixed_vs_router | luna_max → kev_trained_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.03532380 |
| fixed_vs_router | luna_max → kev_trained_on_model_only_high | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.05734710 |
| fixed_vs_router | luna_max → kev_trained_on_model_only_max | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.30910010 |
| fixed_vs_router | luna_xhigh → laya_original_off | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00907836 |
| fixed_vs_router | luna_xhigh → laya_original_on | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.01894490 |
| fixed_vs_router | luna_xhigh → laya_trained_off | 2 | 1/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → laya_trained_on | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00779292 |
| fixed_vs_router | luna_xhigh → kev_original_off | 2 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00152466 |
| fixed_vs_router | luna_xhigh → kev_original_on | 2 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00174950 |
| fixed_vs_router | luna_xhigh → kev_trained_off | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.01547080 |
| fixed_vs_router | luna_xhigh → kev_trained_on | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.01004740 |
| fixed_vs_router | luna_xhigh → laya_original_off_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00138287 |
| fixed_vs_router | luna_xhigh → laya_original_off_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00255135 |
| fixed_vs_router | luna_xhigh → laya_original_off_model_only_max | 2 | 1/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → laya_original_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00262470 |
| fixed_vs_router | luna_xhigh → laya_original_on_model_only_high | 2 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00166075 |
| fixed_vs_router | luna_xhigh → laya_original_on_model_only_max | 2 | 1/1 | 1 | 1/1 | 0.00246240 / 0.01134179 |
| fixed_vs_router | luna_xhigh → laya_trained_off_model_only_low | 2 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00127141 |
| fixed_vs_router | luna_xhigh → laya_trained_off_model_only_high | 2 | 1/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → laya_trained_off_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.01194385 |
| fixed_vs_router | luna_xhigh → laya_trained_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00143242 |
| fixed_vs_router | luna_xhigh → laya_trained_on_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00259735 |
| fixed_vs_router | luna_xhigh → laya_trained_on_model_only_max | 2 | 1/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → kev_original_off_model_only_low | 2 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00150591 |
| fixed_vs_router | luna_xhigh → kev_original_off_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00186484 |
| fixed_vs_router | luna_xhigh → kev_original_off_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00180800 |
| fixed_vs_router | luna_xhigh → kev_original_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00171380 |
| fixed_vs_router | luna_xhigh → kev_original_on_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00348850 |
| fixed_vs_router | luna_xhigh → kev_original_on_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.00410170 |
| fixed_vs_router | luna_xhigh → kev_trained_off_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.01318740 |
| fixed_vs_router | luna_xhigh → kev_trained_off_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.01590660 |
| fixed_vs_router | luna_xhigh → kev_trained_off_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.12910040 |
| fixed_vs_router | luna_xhigh → kev_trained_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.03532380 |
| fixed_vs_router | luna_xhigh → kev_trained_on_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.03429790 |
| fixed_vs_router | luna_xhigh → kev_trained_on_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00246240 / 0.21456160 |

## 实际Router动作

以下登记实际选中模型及请求Native Effort；Model-only组固定档位、只选择模型。教师短评输入Router，不直接写入执行模型消息。

- laya_original_off: `{"gpt-6.1-terra:high": 93, "glm-5.3-flash:high": 232, "gpt-6-luna:high": 87}`
- laya_original_on: `{"gpt-6.1-terra:high": 60, "glm-5.3-flash:high": 218, "gpt-6-luna:high": 75}`
- laya_trained_off: `{"gpt-6.1-terra:high": 80, "glm-5.3-flash:high": 211, "gpt-6-luna:high": 98}`
- laya_trained_on: `{"gpt-6.1-terra:high": 84, "glm-5.3-flash:high": 215, "gpt-6-luna:high": 68}`
- kev_original_off: `{"gpt-6-luna:low": 505}`
- kev_original_on: `{"gpt-6-luna:low": 493}`
- kev_trained_off: `{"gpt-6.1-terra:medium": 960, "gpt-6-luna:medium": 69, "gpt-6-luna:high": 2}`
- kev_trained_on: `{"gpt-6.1-terra:medium": 991, "gpt-6-luna:medium": 55, "gpt-6-luna:high": 4}`
