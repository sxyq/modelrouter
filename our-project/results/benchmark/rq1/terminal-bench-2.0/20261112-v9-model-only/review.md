# Terminal-Bench 2.0 · RQ2 Model-only

官方版本：69671fbaac6d67a7ef0dfec016cc38a64ef7a77c；源码：df5371104cc0fb6d0749bc0bcab69a4e7b56cd46。

**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**

共2136个任务/策略/seed位置；已结束2136，运行中0，未开始0，渠道档位不可用0。有效官方任务评分1/0为753/602，缺有效评分 781，原Verifier依赖失败0位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。

已保存原Harbor Trial 3774次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。

已知模型参考费$87.27435878、教师$0.68958452，合计$87.96394330；4243次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。

费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。

Harbor命令累计墙钟2606512.916004秒，内含官方Trial累计2573005.947402秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。

按逐题表：89/89题已有结束记录；89题已结束全部24个策略。

GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。

本批89题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。

| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | 89题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| laya_original_off_model_only_low | 89 | 16 | 28 | 16/44 = 36.36% | 44/89 | 17.98%—68.54% | 45 | 0 | 0 | 0 | 0.50816062 |
| laya_original_off_model_only_high | 89 | 28 | 18 | 28/46 = 60.87% | 46/89 | 31.46%—79.78% | 43 | 0 | 0 | 0 | 1.11605359 |
| laya_original_off_model_only_max | 89 | 29 | 21 | 29/50 = 58.00% | 50/89 | 32.58%—76.40% | 39 | 0 | 0 | 0 | 2.06150136 |
| laya_original_on_model_only_low | 89 | 17 | 25 | 17/42 = 40.48% | 42/89 | 19.10%—71.91% | 47 | 0 | 0 | 0 | 0.44517847 |
| laya_original_on_model_only_high | 89 | 24 | 24 | 24/48 = 50.00% | 48/89 | 26.97%—73.03% | 41 | 0 | 0 | 0 | 0.80528966 |
| laya_original_on_model_only_max | 89 | 21 | 26 | 21/47 = 44.68% | 47/89 | 23.60%—70.79% | 42 | 0 | 0 | 0 | 2.03696939 |
| laya_trained_off_model_only_low | 89 | 13 | 35 | 13/48 = 27.08% | 48/89 | 14.61%—60.67% | 41 | 0 | 0 | 0 | 0.42719892 |
| laya_trained_off_model_only_high | 89 | 28 | 21 | 28/49 = 57.14% | 49/89 | 31.46%—76.40% | 40 | 0 | 0 | 0 | 0.89332320 |
| laya_trained_off_model_only_max | 89 | 29 | 22 | 29/51 = 56.86% | 51/89 | 32.58%—75.28% | 38 | 0 | 0 | 0 | 1.78408169 |
| laya_trained_on_model_only_low | 89 | 18 | 30 | 18/48 = 37.50% | 48/89 | 20.22%—66.29% | 41 | 0 | 0 | 0 | 0.49432384 |
| laya_trained_on_model_only_high | 89 | 23 | 21 | 23/44 = 52.27% | 44/89 | 25.84%—76.40% | 45 | 0 | 0 | 0 | 1.08252218 |
| laya_trained_on_model_only_max | 89 | 25 | 20 | 25/45 = 55.56% | 45/89 | 28.09%—77.53% | 44 | 0 | 0 | 0 | 1.47773202 |
| kev_original_off_model_only_low | 89 | 16 | 42 | 16/58 = 27.59% | 58/89 | 17.98%—52.81% | 31 | 0 | 0 | 0 | 0.36722533 |
| kev_original_off_model_only_high | 89 | 29 | 28 | 29/57 = 50.88% | 57/89 | 32.58%—68.54% | 32 | 0 | 0 | 0 | 0.67544054 |
| kev_original_off_model_only_max | 89 | 25 | 18 | 25/43 = 58.14% | 43/89 | 28.09%—79.78% | 46 | 0 | 0 | 0 | 1.21152441 |
| kev_original_on_model_only_low | 89 | 18 | 40 | 18/58 = 31.03% | 58/89 | 20.22%—55.06% | 31 | 0 | 0 | 0 | 0.43126773 |
| kev_original_on_model_only_high | 89 | 32 | 26 | 32/58 = 55.17% | 58/89 | 35.96%—70.79% | 31 | 0 | 0 | 0 | 0.95115073 |
| kev_original_on_model_only_max | 89 | 32 | 19 | 32/51 = 62.75% | 51/89 | 35.96%—78.65% | 38 | 0 | 0 | 0 | 1.25256098 |
| kev_trained_off_model_only_low | 89 | 60 | 24 | 60/84 = 71.43% | 84/89 | 67.42%—73.03% | 5 | 0 | 0 | 0 | 5.84291600 |
| kev_trained_off_model_only_high | 89 | 58 | 23 | 58/81 = 71.60% | 81/89 | 65.17%—74.16% | 8 | 0 | 0 | 0 | 7.92836793 |
| kev_trained_off_model_only_max | 89 | 49 | 24 | 49/73 = 67.12% | 73/89 | 55.06%—73.03% | 16 | 0 | 0 | 0 | 22.20897076 |
| kev_trained_on_model_only_low | 89 | 57 | 27 | 57/84 = 67.86% | 84/89 | 64.04%—69.66% | 5 | 0 | 0 | 0 | 5.50536506 |
| kev_trained_on_model_only_high | 89 | 58 | 19 | 58/77 = 75.32% | 77/89 | 65.17%—78.65% | 12 | 0 | 0 | 0 | 8.18013693 |
| kev_trained_on_model_only_max | 89 | 48 | 21 | 48/69 = 69.57% | 69/89 | 53.93%—76.40% | 20 | 0 | 0 | 0 | 20.27668195 |

实际执行跨度：2026-11-12T03:19:08.007951+00:00至2026-12-11T04:53:56.194944+00:00，2511288.186993秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。


评分覆盖是已取得有效官方评分的任务数/89；通过率区间把其余位置分别按全部未通过或全部通过计算。

已报告输入484,104,453、输出14,983,700 Token；4,226次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。

Router本地前向另报告输入125,037,118、输出1,404,777 Token；177次决策缺用量。其计算费用按A6000资源计量，美元单价未知。

Provider实际报告缓存读取365,382,317 Token；5045次请求未报告缓存读取；跨模型物理KV共享未知。

教师请求2801次，短评实际输入Router 3657次；同一短评可由多次决策消费。

Provider实际额外重试19868次；已记录技术恢复1641次，涉及1409个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。

Provider报告输出超过请求额度294次；其中5个额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。

已记录Router输入截断0次，涉及0个位置；原输入及官方结果保留在逐Episode表。


## 已报告Native Effort差异

以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。

| 请求模型 | 请求Effort | 返回Effort | 请求次数 |
|---|---|---|---:|
| gpt-6-luna | low | medium | 1 |
| gpt-6.1-terra | max | xhigh | 6 |

## Episode结束事件

按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。

| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |
|---|---:|---:|---:|
| AgentTimeoutError | 63 | 180 | 139 |
| NO_RECORDED_ERROR | 689 | 372 | 7 |
| NonZeroAgentExitCodeError | 0 | 0 | 604 |
| OutputTokenExceededError | 1 | 50 | 6 |
| ProviderResponseError | 0 | 0 | 2 |
| URLError | 0 | 0 | 12 |
| ValueError | 0 | 0 | 1 |
| VerifierTimeoutError | 0 | 0 | 10 |

## 同题训练、教师与消融对照

评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。

| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |
|---|---|---:|---:|---:|---:|---|
| teacher | laya_original_off → laya_original_on | 8 | 5/5 | 4 | 3/3 | 0.06637100 / 0.05675845 |
| teacher | laya_trained_off → laya_trained_on | 12 | 8/9 | 4 | 2/2 | 0.03983676 / 0.03845006 |
| teacher | kev_original_off → kev_original_on | 30 | 16/14 | 11 | 5/4 | 0.05562540 / 0.06082787 |
| teacher | kev_trained_off → kev_trained_on | 73 | 55/49 | 16 | 15/15 | 0.77648032 / 0.67823773 |
| teacher | laya_original_off_model_only_high → laya_original_on_model_only_high | 39 | 25/21 | 14 | 13/11 | 0.17783724 / 0.09686220 |
| teacher | laya_trained_off_model_only_high → laya_trained_on_model_only_high | 39 | 24/20 | 9 | 7/6 | 0.05737206 / 0.02962023 |
| teacher | kev_original_off_model_only_high → kev_original_on_model_only_high | 51 | 28/29 | 16 | 10/10 | 0.10207932 / 0.17348474 |
| teacher | kev_trained_off_model_only_high → kev_trained_on_model_only_high | 74 | 54/55 | 19 | 15/17 | 1.20194210 / 0.90853290 |
| teacher | laya_original_off_model_only_low → laya_original_on_model_only_low | 39 | 15/16 | 14 | 9/10 | 0.09454854 / 0.06816170 |
| teacher | laya_trained_off_model_only_low → laya_trained_on_model_only_low | 39 | 11/14 | 13 | 6/6 | 0.05695601 / 0.04980155 |
| teacher | kev_original_off_model_only_low → kev_original_on_model_only_low | 51 | 15/18 | 19 | 7/10 | 0.07003935 / 0.06494806 |
| teacher | kev_trained_off_model_only_low → kev_trained_on_model_only_low | 84 | 60/57 | 16 | 12/12 | 1.05446600 / 0.91671990 |
| teacher | laya_original_off_model_only_max → laya_original_on_model_only_max | 42 | 24/19 | 5 | 4/5 | 0.08708049 / 0.13727857 |
| teacher | laya_trained_off_model_only_max → laya_trained_on_model_only_max | 38 | 24/20 | 6 | 5/5 | 0.07046604 / 0.08377243 |
| teacher | kev_original_off_model_only_max → kev_original_on_model_only_max | 39 | 24/25 | 16 | 10/11 | 0.19672380 / 0.14892206 |
| teacher | kev_trained_off_model_only_max → kev_trained_on_model_only_max | 66 | 46/48 | 10 | 8/8 | 1.44344480 / 1.44001722 |
| training | laya_original_off → laya_trained_off | 11 | 7/8 | 6 | 3/3 | 0.20870870 / 0.41563877 |
| training | laya_original_on → laya_trained_on | 9 | 4/7 | 3 | 2/2 | 0.03557600 / 0.02686372 |
| training | kev_original_off → kev_trained_off | 35 | 19/26 | 29 | 16/22 | 0.16901328 / 1.45753554 |
| training | kev_original_on → kev_trained_on | 34 | 16/26 | 6 | 2/5 | 0.03270502 / 0.27562508 |
| training | laya_original_off_model_only_high → laya_trained_off_model_only_high | 40 | 26/23 | 12 | 10/9 | 0.12355054 / 0.15023028 |
| training | laya_original_on_model_only_high → laya_trained_on_model_only_high | 38 | 21/18 | 9 | 7/6 | 0.05598340 / 0.05650303 |
| training | kev_original_off_model_only_high → kev_trained_off_model_only_high | 54 | 28/40 | 18 | 11/13 | 0.15584306 / 1.26321520 |
| training | kev_original_on_model_only_high → kev_trained_on_model_only_high | 52 | 29/39 | 8 | 5/8 | 0.05701220 / 0.32804080 |
| training | laya_original_off_model_only_low → laya_trained_off_model_only_low | 39 | 15/12 | 14 | 8/6 | 0.06814930 / 0.05659337 |
| training | laya_original_on_model_only_low → laya_trained_on_model_only_low | 38 | 16/16 | 10 | 8/5 | 0.04734888 / 0.03517038 |
| training | kev_original_off_model_only_low → kev_trained_off_model_only_low | 56 | 15/41 | 20 | 5/15 | 0.11252502 / 1.39816860 |
| training | kev_original_on_model_only_low → kev_trained_on_model_only_low | 55 | 17/39 | 10 | 4/9 | 0.03066678 / 0.53483080 |
| training | laya_original_off_model_only_max → laya_trained_off_model_only_max | 40 | 24/25 | 5 | 4/5 | 0.11812642 / 0.07792263 |
| training | laya_original_on_model_only_max → laya_trained_on_model_only_max | 36 | 18/19 | 6 | 4/4 | 0.15511911 / 0.12221184 |
| training | kev_original_off_model_only_max → kev_trained_off_model_only_max | 38 | 24/23 | 10 | 4/6 | 0.13292634 / 1.90964460 |
| training | kev_original_on_model_only_max → kev_trained_on_model_only_max | 45 | 28/33 | 10 | 8/8 | 0.08273470 / 1.44001722 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_low | 8 | 6/4 | 4 | 3/3 | 0.08012812 / 0.00879212 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_high | 8 | 5/5 | 3 | 3/3 | 0.06417300 / 0.00597012 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_max | 9 | 7/7 | 1 | 1/1 | 0.02697344 / 0.01794657 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_low | 8 | 4/3 | 4 | 3/3 | 0.05698720 / 0.02429480 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_high | 9 | 4/2 | 4 | 3/2 | 0.05698720 / 0.01642984 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_max | 8 | 4/3 | 2 | 1/2 | 0.02137165 / 0.04565129 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_low | 9 | 5/3 | 3 | 2/1 | 0.02535785 / 0.01546241 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_high | 11 | 7/8 | 2 | 2/2 | 0.02294415 / 0.00814146 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_max | 14 | 9/9 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_low | 10 | 7/5 | 1 | 1/1 | 0.00779292 / 0.00143242 |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_high | 8 | 6/4 | 1 | 1/1 | 0.00779292 / 0.00259735 |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_max | 8 | 6/4 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_low | 31 | 17/9 | 17 | 10/6 | 0.09329511 / 0.06284519 |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_high | 31 | 17/16 | 15 | 9/9 | 0.08127899 / 0.08385786 |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_max | 28 | 17/17 | 12 | 8/8 | 0.06797543 / 0.13408764 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_low | 30 | 15/12 | 5 | 4/4 | 0.01823818 / 0.01475376 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_high | 30 | 14/17 | 6 | 4/5 | 0.02812776 / 0.02967738 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_max | 30 | 14/18 | 7 | 4/6 | 0.02938436 / 0.04844750 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_low | 75 | 54/54 | 37 | 27/24 | 2.20390060 / 2.52788940 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_high | 73 | 54/52 | 32 | 26/21 | 1.95579145 / 2.97997250 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_max | 64 | 50/43 | 19 | 17/13 | 1.16669792 / 3.85532450 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_low | 74 | 47/52 | 4 | 4/4 | 0.19970436 / 0.21537290 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_high | 68 | 43/52 | 7 | 7/7 | 0.32928409 / 0.26736980 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_max | 60 | 41/43 | 4 | 4/4 | 0.12497160 / 0.62623110 |
| native_effort | kev_original_off_model_only_high → kev_original_off_model_only_low | 56 | 28/15 | 24 | 16/10 | 0.17964438 / 0.12295716 |
| native_effort | kev_original_off_model_only_high → kev_original_off_model_only_max | 43 | 26/25 | 15 | 11/10 | 0.08390048 / 0.18324446 |
| native_effort | kev_original_off_model_only_low → kev_original_off_model_only_max | 42 | 12/25 | 16 | 6/10 | 0.04844617 / 0.19672380 |
| native_effort | kev_original_on_model_only_high → kev_original_on_model_only_low | 52 | 30/18 | 16 | 10/8 | 0.17338944 / 0.05541896 |
| native_effort | kev_original_on_model_only_high → kev_original_on_model_only_max | 46 | 27/29 | 15 | 9/12 | 0.10794812 / 0.16556864 |
| native_effort | kev_original_on_model_only_low → kev_original_on_model_only_max | 44 | 17/28 | 18 | 9/14 | 0.05689664 / 0.18071236 |
| native_effort | kev_trained_off_model_only_high → kev_trained_off_model_only_low | 80 | 57/58 | 46 | 31/34 | 3.99716760 / 2.83052660 |
| native_effort | kev_trained_off_model_only_high → kev_trained_off_model_only_max | 70 | 52/48 | 30 | 22/22 | 2.65602510 / 5.43327780 |
| native_effort | kev_trained_off_model_only_low → kev_trained_off_model_only_max | 73 | 55/49 | 29 | 23/22 | 1.85597500 / 5.34726500 |
| native_effort | kev_trained_on_model_only_high → kev_trained_on_model_only_low | 76 | 57/53 | 14 | 12/12 | 0.77765950 / 0.66189330 |
| native_effort | kev_trained_on_model_only_high → kev_trained_on_model_only_max | 65 | 54/47 | 11 | 10/9 | 0.58716300 / 1.45793894 |
| native_effort | kev_trained_on_model_only_low → kev_trained_on_model_only_max | 69 | 52/48 | 9 | 8/7 | 0.48777490 / 1.20326054 |
| native_effort | laya_original_off_model_only_high → laya_original_off_model_only_low | 40 | 25/16 | 17 | 14/11 | 0.14756723 / 0.09762279 |
| native_effort | laya_original_off_model_only_high → laya_original_off_model_only_max | 41 | 26/23 | 9 | 8/7 | 0.09967304 / 0.20675639 |
| native_effort | laya_original_off_model_only_low → laya_original_off_model_only_max | 38 | 16/22 | 8 | 5/6 | 0.05327128 / 0.20219777 |
| native_effort | laya_original_on_model_only_high → laya_original_on_model_only_low | 37 | 18/14 | 12 | 9/9 | 0.07933176 / 0.06437866 |
| native_effort | laya_original_on_model_only_high → laya_original_on_model_only_max | 37 | 19/15 | 10 | 7/7 | 0.06155493 / 0.24158037 |
| native_effort | laya_original_on_model_only_low → laya_original_on_model_only_max | 38 | 16/18 | 9 | 6/6 | 0.04526463 / 0.21935646 |
| native_effort | laya_trained_off_model_only_high → laya_trained_off_model_only_low | 44 | 27/11 | 14 | 10/5 | 0.16993091 / 0.07734146 |
| native_effort | laya_trained_off_model_only_high → laya_trained_off_model_only_max | 39 | 24/24 | 7 | 5/6 | 0.05319704 / 0.10616001 |
| native_effort | laya_trained_off_model_only_low → laya_trained_off_model_only_max | 38 | 12/23 | 8 | 3/7 | 0.03653312 / 0.11810386 |
| native_effort | laya_trained_on_model_only_high → laya_trained_on_model_only_low | 38 | 19/17 | 13 | 9/8 | 0.07430051 / 0.04914636 |
| native_effort | laya_trained_on_model_only_high → laya_trained_on_model_only_max | 31 | 17/17 | 6 | 4/5 | 0.02353585 / 0.10993802 |
| native_effort | laya_trained_on_model_only_low → laya_trained_on_model_only_max | 33 | 15/18 | 7 | 4/5 | 0.07816059 / 0.14881487 |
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

- laya_original_off_model_only_low: `{"glm-5.3-flash:low": 351, "gpt-6-luna:low": 554}`
- laya_original_off_model_only_high: `{"glm-5.3-flash:high": 353, "gpt-6-luna:high": 748}`
- laya_original_off_model_only_max: `{"glm-5.3-flash:max": 1332, "gpt-6-luna:max": 268}`
- laya_original_on_model_only_low: `{"glm-5.3-flash:low": 332, "gpt-6-luna:low": 513}`
- laya_original_on_model_only_high: `{"glm-5.3-flash:high": 217, "gpt-6-luna:high": 806}`
- laya_original_on_model_only_max: `{"glm-5.3-flash:max": 1166, "gpt-6-luna:max": 237}`
- laya_trained_off_model_only_low: `{"glm-5.3-flash:low": 310, "gpt-6-luna:low": 547}`
- laya_trained_off_model_only_high: `{"glm-5.3-flash:high": 309, "gpt-6-luna:high": 756}`
- laya_trained_off_model_only_max: `{"glm-5.3-flash:max": 1318, "gpt-6-luna:max": 238}`
- laya_trained_on_model_only_low: `{"glm-5.3-flash:low": 336, "gpt-6-luna:low": 493}`
- laya_trained_on_model_only_high: `{"glm-5.3-flash:high": 263, "gpt-6-luna:high": 800}`
- laya_trained_on_model_only_max: `{"glm-5.3-flash:max": 1122, "gpt-6-luna:max": 240}`
- kev_original_off_model_only_low: `{"gpt-6-luna:low": 774}`
- kev_original_off_model_only_high: `{"gpt-6-luna:high": 974}`
- kev_original_off_model_only_max: `{"gpt-6-luna:max": 982}`
- kev_original_on_model_only_low: `{"gpt-6-luna:low": 816}`
- kev_original_on_model_only_high: `{"gpt-6-luna:high": 1056}`
- kev_original_on_model_only_max: `{"gpt-6-luna:max": 897}`
- kev_trained_off_model_only_low: `{"gpt-6.1-terra:low": 1309, "gpt-6-luna:low": 5}`
- kev_trained_off_model_only_high: `{"gpt-6.1-terra:high": 1405, "gpt-6-luna:high": 19}`
- kev_trained_off_model_only_max: `{"gpt-6.1-terra:max": 2046, "gpt-6-luna:max": 40}`
- kev_trained_on_model_only_low: `{"gpt-6.1-terra:low": 1321, "gpt-6-luna:low": 11}`
- kev_trained_on_model_only_high: `{"gpt-6.1-terra:high": 1400, "gpt-6-luna:high": 19}`
- kev_trained_on_model_only_max: `{"gpt-6.1-terra:max": 1950, "gpt-6-luna:max": 46}`
