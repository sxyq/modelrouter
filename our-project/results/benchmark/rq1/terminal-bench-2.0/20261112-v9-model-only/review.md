# Terminal-Bench 2.0 · RQ2 Model-only

官方版本：69671fbaac6d67a7ef0dfec016cc38a64ef7a77c；源码：7f44170bfbd031ed09e8e3842d8570635e30595a。

**Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。**

共2136个任务/策略/seed位置；已结束2135，运行中1，未开始0，渠道档位不可用0。有效官方任务评分1/0为721/589，缺有效评分 822，原Verifier依赖失败3位置另列；固定组已报告档位不符另列，Router组保留实际Reward及内部请求/返回档位差异。

已保存原Harbor Trial 3611次。恢复尝试保留原Trial、原失败及费用；逐位置评分采用最后有效Trial；无有效评分时列最新Trial，全部尝试计入费用与时长。

已知模型参考费$83.36023026、教师$0.64807735，合计$84.00830761；3994次请求费用未知。供应商实收、Router、工具、CPU/GPU和VM美元价缺失，完整现金费用未知。

费用主表包含全部已结束尝试。逐Episode表的latest_trial_*字段单列最后一次运行的参考费和API Token。official_reward保留原分数；缺有效评分包含未返回Reward及已记录请求/资源故障的原0。官方测试依赖缺失且未执行任务断言的尝试另列。

Harbor命令累计墙钟2390712.658675秒，内含官方Trial累计2357568.230631秒；差值包含CLI启动、退出及已发生的等待。以上是并发尝试时长之和。

按逐题表：89/89题已有结束记录；88题已结束全部24个策略。

GLM Low/High/Max按请求档位分组，返回档位未报告；Luna/Terra的请求与返回档位逐次登记。

本批89题，旧2.1不计入。独立于训练/选择和历史暴露分别列出；缺有效评分不补0，完整实收与资源USD保持未知。已报告档位冲突的官方结果保留在逐Episode表，并从按请求档位主比较中另列。通过率分母仅为该策略已取得的有效官方评分任务。

| 策略 | 已结束 | Reward1 | Reward0 | 有效评分通过率 | 评分覆盖 | 89题通过率区间 | 缺有效评分 | 运行中 | 未开始 | 渠道档位不可用 | 已知模型+教师USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| laya_original_off_model_only_low | 89 | 15 | 27 | 15/42 = 35.71% | 42/89 | 16.85%—69.66% | 47 | 0 | 0 | 0 | 0.48212642 |
| laya_original_off_model_only_high | 89 | 28 | 18 | 28/46 = 60.87% | 46/89 | 31.46%—79.78% | 43 | 0 | 0 | 0 | 1.08233548 |
| laya_original_off_model_only_max | 89 | 28 | 21 | 28/49 = 57.14% | 49/89 | 31.46%—76.40% | 40 | 0 | 0 | 0 | 1.94175772 |
| laya_original_on_model_only_low | 89 | 17 | 25 | 17/42 = 40.48% | 42/89 | 19.10%—71.91% | 47 | 0 | 0 | 0 | 0.43190466 |
| laya_original_on_model_only_high | 89 | 23 | 23 | 23/46 = 50.00% | 46/89 | 25.84%—74.16% | 43 | 0 | 0 | 0 | 0.74278084 |
| laya_original_on_model_only_max | 89 | 21 | 26 | 21/47 = 44.68% | 47/89 | 23.60%—70.79% | 42 | 0 | 0 | 0 | 1.90394219 |
| laya_trained_off_model_only_low | 89 | 13 | 35 | 13/48 = 27.08% | 48/89 | 14.61%—60.67% | 41 | 0 | 0 | 0 | 0.39235961 |
| laya_trained_off_model_only_high | 89 | 27 | 21 | 27/48 = 56.25% | 48/89 | 30.34%—76.40% | 41 | 0 | 0 | 0 | 0.81713114 |
| laya_trained_off_model_only_max | 89 | 29 | 21 | 29/50 = 58.00% | 50/89 | 32.58%—76.40% | 39 | 0 | 0 | 0 | 1.74112063 |
| laya_trained_on_model_only_low | 89 | 18 | 27 | 18/45 = 40.00% | 45/89 | 20.22%—69.66% | 44 | 0 | 0 | 0 | 0.40701942 |
| laya_trained_on_model_only_high | 89 | 23 | 19 | 23/42 = 54.76% | 42/89 | 25.84%—78.65% | 47 | 0 | 0 | 0 | 0.74126220 |
| laya_trained_on_model_only_max | 89 | 24 | 20 | 24/44 = 54.55% | 44/89 | 26.97%—77.53% | 45 | 0 | 0 | 0 | 1.38087152 |
| kev_original_off_model_only_low | 89 | 13 | 42 | 13/55 = 23.64% | 55/89 | 14.61%—52.81% | 33 | 0 | 0 | 0 | 0.34956844 |
| kev_original_off_model_only_high | 89 | 27 | 28 | 27/55 = 49.09% | 55/89 | 30.34%—68.54% | 33 | 0 | 0 | 0 | 0.63281860 |
| kev_original_off_model_only_max | 89 | 24 | 18 | 24/42 = 57.14% | 42/89 | 26.97%—79.78% | 46 | 0 | 0 | 0 | 1.20223254 |
| kev_original_on_model_only_low | 89 | 15 | 40 | 15/55 = 27.27% | 55/89 | 16.85%—55.06% | 34 | 0 | 0 | 0 | 0.42452199 |
| kev_original_on_model_only_high | 89 | 31 | 26 | 31/57 = 54.39% | 57/89 | 34.83%—70.79% | 32 | 0 | 0 | 0 | 0.94248071 |
| kev_original_on_model_only_max | 89 | 32 | 19 | 32/51 = 62.75% | 51/89 | 35.96%—78.65% | 38 | 0 | 0 | 0 | 1.25088487 |
| kev_trained_off_model_only_low | 88 | 56 | 24 | 56/80 = 70.00% | 80/89 | 62.92%—73.03% | 8 | 1 | 0 | 0 | 5.66839360 |
| kev_trained_off_model_only_high | 89 | 55 | 23 | 55/78 = 70.51% | 78/89 | 61.80%—74.16% | 11 | 0 | 0 | 0 | 7.78572353 |
| kev_trained_off_model_only_max | 89 | 47 | 22 | 47/69 = 68.12% | 69/89 | 52.81%—75.28% | 20 | 0 | 0 | 0 | 20.93931066 |
| kev_trained_on_model_only_low | 89 | 53 | 26 | 53/79 = 67.09% | 79/89 | 59.55%—70.79% | 10 | 0 | 0 | 0 | 5.27088931 |
| kev_trained_on_model_only_high | 89 | 56 | 18 | 56/74 = 75.68% | 74/89 | 62.92%—79.78% | 15 | 0 | 0 | 0 | 7.63349478 |
| kev_trained_on_model_only_max | 89 | 46 | 20 | 46/66 = 69.70% | 66/89 | 51.69%—77.53% | 23 | 0 | 0 | 0 | 19.84337675 |

实际执行跨度：2026-11-12T03:19:08.007951+00:00至2026-12-03T18:07:09.954742+00:00，1867681.946791秒；按最早COMMAND_START与最晚COMMAND_END计算，包含批次间等待。


评分覆盖是已取得有效官方评分的任务数/89；通过率区间把其余位置分别按全部未通过或全部通过计算。

已报告输入465,345,864、输出14,358,409 Token；3,977次请求缺用量。推理包含在输出内，缓存读取包含在输入内，各只计一次；数值包含模型、教师及全部已发生尝试。

Router本地前向另报告输入119,954,222、输出1,362,424 Token；165次决策缺用量。其计算费用按A6000资源计量，美元单价未知。

Provider实际报告缓存读取355,034,315 Token；4597次请求未报告缓存读取；跨模型物理KV共享未知。

教师请求2686次，短评实际输入Router 3519次；同一短评可由多次决策消费。

Provider实际额外重试16638次；已记录技术恢复1479次，涉及1405个位置。最多额外100次，原任务时限有效，4096输出耗尽不重试；逐尝试原因、耗时及已知消费沿PROVIDER_ATTEMPT和account_attempts保存。

Provider报告输出超过请求额度282次；其中4个额度终止位置单列渠道故障，原官方Reward及全部费用保留。请求额度内的正常length原0继续保留；不因本项重复已评分任务。

已记录Router输入截断0次，涉及0个位置；原输入及官方结果保留在逐Episode表。


## 已报告Native Effort差异

以下保留实际请求与返回档位，不改请求标签；登记菜单不代表渠道逐档已经确认。

| 请求模型 | 请求Effort | 返回Effort | 请求次数 |
|---|---|---|---:|
| gpt-6.1-terra | max | xhigh | 6 |

## Episode结束事件

按每个位置最后结束的原Harbor Trial记录；超时且取得Reward的两项事实同时保留。

| 原异常类型 | Reward1 | Reward0 | 缺有效评分 |
|---|---:|---:|---:|
| AgentTimeoutError | 56 | 172 | 168 |
| JSONDecodeError | 0 | 0 | 1 |
| NO_RECORDED_ERROR | 664 | 367 | 4 |
| NonZeroAgentExitCodeError | 0 | 0 | 604 |
| OutputTokenExceededError | 1 | 50 | 4 |
| ProviderResponseError | 0 | 0 | 2 |
| RuntimeError | 0 | 0 | 23 |
| URLError | 0 | 0 | 12 |
| ValueError | 0 | 0 | 1 |
| VerifierTimeoutError | 0 | 0 | 7 |

## 同题训练、教师与消融对照

评分对只包含两侧均有有效任务评分的同题同seed；费用对是其中两侧请求参考费均齐全的子集。通过数差异与费用差异分别按对应集合报告。

| 因素 | 左侧 → 右侧 | 评分对 | 通过数左/右 | 费用齐全对 | 费用对通过数左/右 | 参考费左/右USD |
|---|---|---:|---:|---:|---:|---|
| teacher | laya_original_off → laya_original_on | 6 | 3/3 | 4 | 3/3 | 0.06637100 / 0.05675845 |
| teacher | laya_trained_off → laya_trained_on | 10 | 6/7 | 4 | 2/2 | 0.03983676 / 0.03845006 |
| teacher | kev_original_off → kev_original_on | 27 | 15/13 | 11 | 5/4 | 0.05562540 / 0.06082787 |
| teacher | kev_trained_off → kev_trained_on | 64 | 48/45 | 16 | 15/15 | 0.77648032 / 0.67823773 |
| teacher | laya_original_off_model_only_high → laya_original_on_model_only_high | 38 | 24/20 | 14 | 13/11 | 0.17783724 / 0.09686220 |
| teacher | laya_trained_off_model_only_high → laya_trained_on_model_only_high | 37 | 22/19 | 9 | 7/6 | 0.05737206 / 0.02962023 |
| teacher | kev_original_off_model_only_high → kev_original_on_model_only_high | 49 | 26/27 | 16 | 10/10 | 0.10207932 / 0.17348474 |
| teacher | kev_trained_off_model_only_high → kev_trained_on_model_only_high | 71 | 52/53 | 18 | 14/16 | 1.10536290 / 0.87211720 |
| teacher | laya_original_off_model_only_low → laya_original_on_model_only_low | 39 | 15/16 | 14 | 9/10 | 0.09454854 / 0.06816170 |
| teacher | laya_trained_off_model_only_low → laya_trained_on_model_only_low | 39 | 11/14 | 13 | 6/6 | 0.05695601 / 0.04980155 |
| teacher | kev_original_off_model_only_low → kev_original_on_model_only_low | 47 | 12/14 | 18 | 6/9 | 0.06853344 / 0.06323426 |
| teacher | kev_trained_off_model_only_low → kev_trained_on_model_only_low | 78 | 54/53 | 16 | 12/12 | 1.05446600 / 0.91671990 |
| teacher | laya_original_off_model_only_max → laya_original_on_model_only_max | 41 | 23/18 | 5 | 4/5 | 0.08708049 / 0.13727857 |
| teacher | laya_trained_off_model_only_max → laya_trained_on_model_only_max | 38 | 24/20 | 6 | 5/5 | 0.07046604 / 0.08377243 |
| teacher | kev_original_off_model_only_max → kev_original_on_model_only_max | 38 | 23/24 | 16 | 10/11 | 0.19672380 / 0.14892206 |
| teacher | kev_trained_off_model_only_max → kev_trained_on_model_only_max | 63 | 45/46 | 10 | 8/8 | 1.44344480 / 1.44001722 |
| training | laya_original_off → laya_trained_off | 9 | 5/6 | 6 | 3/3 | 0.20870870 / 0.41563877 |
| training | laya_original_on → laya_trained_on | 8 | 3/6 | 3 | 2/2 | 0.03557600 / 0.02686372 |
| training | kev_original_off → kev_trained_off | 31 | 17/23 | 29 | 16/22 | 0.16901328 / 1.45753554 |
| training | kev_original_on → kev_trained_on | 31 | 14/25 | 6 | 2/5 | 0.03270502 / 0.27562508 |
| training | laya_original_off_model_only_high → laya_trained_off_model_only_high | 39 | 25/22 | 12 | 10/9 | 0.12355054 / 0.15023028 |
| training | laya_original_on_model_only_high → laya_trained_on_model_only_high | 36 | 20/17 | 9 | 7/6 | 0.05598340 / 0.05650303 |
| training | kev_original_off_model_only_high → kev_trained_off_model_only_high | 50 | 24/37 | 18 | 11/13 | 0.15584306 / 1.26321520 |
| training | kev_original_on_model_only_high → kev_trained_on_model_only_high | 50 | 27/37 | 8 | 5/8 | 0.05701220 / 0.32804080 |
| training | laya_original_off_model_only_low → laya_trained_off_model_only_low | 39 | 15/12 | 14 | 8/6 | 0.06814930 / 0.05659337 |
| training | laya_original_on_model_only_low → laya_trained_on_model_only_low | 38 | 16/16 | 10 | 8/5 | 0.04734888 / 0.03517038 |
| training | kev_original_off_model_only_low → kev_trained_off_model_only_low | 51 | 11/36 | 19 | 4/14 | 0.11101911 / 1.38498120 |
| training | kev_original_on_model_only_low → kev_trained_on_model_only_low | 50 | 13/35 | 10 | 4/9 | 0.03066678 / 0.53483080 |
| training | laya_original_off_model_only_max → laya_trained_off_model_only_max | 39 | 23/24 | 5 | 4/5 | 0.11812642 / 0.07792263 |
| training | laya_original_on_model_only_max → laya_trained_on_model_only_max | 36 | 18/19 | 6 | 4/4 | 0.15511911 / 0.12221184 |
| training | kev_original_off_model_only_max → kev_trained_off_model_only_max | 35 | 22/21 | 10 | 4/6 | 0.13292634 / 1.90964460 |
| training | kev_original_on_model_only_max → kev_trained_on_model_only_max | 42 | 25/31 | 10 | 8/8 | 0.08273470 / 1.44001722 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_low | 6 | 4/3 | 4 | 3/3 | 0.08012812 / 0.00879212 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_high | 8 | 5/5 | 3 | 3/3 | 0.06417300 / 0.00597012 |
| joint_vs_model_only | laya_original_off → laya_original_off_model_only_max | 8 | 6/6 | 1 | 1/1 | 0.02697344 / 0.01794657 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_low | 6 | 3/3 | 4 | 3/3 | 0.05698720 / 0.02429480 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_high | 7 | 3/2 | 4 | 3/2 | 0.05698720 / 0.01642984 |
| joint_vs_model_only | laya_original_on → laya_original_on_model_only_max | 6 | 3/2 | 2 | 1/2 | 0.02137165 / 0.04565129 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_low | 6 | 3/2 | 3 | 2/1 | 0.02535785 / 0.01546241 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_high | 7 | 4/4 | 2 | 2/2 | 0.02294415 / 0.00814146 |
| joint_vs_model_only | laya_trained_off → laya_trained_off_model_only_max | 11 | 7/7 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_low | 8 | 6/5 | 1 | 1/1 | 0.00779292 / 0.00143242 |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_high | 7 | 5/4 | 1 | 1/1 | 0.00779292 / 0.00259735 |
| joint_vs_model_only | laya_trained_on → laya_trained_on_model_only_max | 8 | 6/4 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_low | 27 | 14/7 | 16 | 9/5 | 0.09177045 / 0.06133928 |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_high | 27 | 14/13 | 15 | 9/9 | 0.08127899 / 0.08385786 |
| joint_vs_model_only | kev_original_off → kev_original_off_model_only_max | 25 | 15/15 | 12 | 8/8 | 0.06797543 / 0.13408764 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_low | 28 | 13/11 | 5 | 4/4 | 0.01823818 / 0.01475376 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_high | 28 | 12/16 | 6 | 4/5 | 0.02812776 / 0.02967738 |
| joint_vs_model_only | kev_original_on → kev_original_on_model_only_max | 28 | 12/17 | 7 | 4/6 | 0.02938436 / 0.04844750 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_low | 63 | 44/42 | 37 | 27/24 | 2.20390060 / 2.52788940 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_high | 63 | 46/43 | 32 | 26/21 | 1.95579145 / 2.97997250 |
| joint_vs_model_only | kev_trained_off → kev_trained_off_model_only_max | 54 | 41/36 | 19 | 17/13 | 1.16669792 / 3.85532450 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_low | 63 | 41/42 | 4 | 4/4 | 0.19970436 / 0.21537290 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_high | 58 | 39/44 | 7 | 7/7 | 0.32928409 / 0.26736980 |
| joint_vs_model_only | kev_trained_on → kev_trained_on_model_only_max | 52 | 35/37 | 4 | 4/4 | 0.12497160 / 0.62623110 |
| native_effort | kev_original_off_model_only_high → kev_original_off_model_only_low | 53 | 25/13 | 23 | 15/9 | 0.17777954 / 0.12145125 |
| native_effort | kev_original_off_model_only_high → kev_original_off_model_only_max | 41 | 24/23 | 15 | 11/10 | 0.08390048 / 0.18324446 |
| native_effort | kev_original_off_model_only_low → kev_original_off_model_only_max | 40 | 10/23 | 15 | 5/9 | 0.04694026 / 0.19491580 |
| native_effort | kev_original_on_model_only_high → kev_original_on_model_only_low | 49 | 27/15 | 16 | 10/8 | 0.17338944 / 0.05541896 |
| native_effort | kev_original_on_model_only_high → kev_original_on_model_only_max | 45 | 26/28 | 15 | 9/12 | 0.10794812 / 0.16556864 |
| native_effort | kev_original_on_model_only_low → kev_original_on_model_only_max | 41 | 14/26 | 18 | 9/14 | 0.05689664 / 0.18071236 |
| native_effort | kev_trained_off_model_only_high → kev_trained_off_model_only_low | 76 | 54/54 | 45 | 30/33 | 3.90058840 / 2.76628680 |
| native_effort | kev_trained_off_model_only_high → kev_trained_off_model_only_max | 66 | 48/46 | 29 | 21/21 | 2.55944590 / 5.26754120 |
| native_effort | kev_trained_off_model_only_low → kev_trained_off_model_only_max | 67 | 49/45 | 28 | 22/21 | 1.79173520 / 5.18152840 |
| native_effort | kev_trained_on_model_only_high → kev_trained_on_model_only_low | 71 | 54/50 | 14 | 12/12 | 0.77765950 / 0.66189330 |
| native_effort | kev_trained_on_model_only_high → kev_trained_on_model_only_max | 63 | 52/46 | 11 | 10/9 | 0.58716300 / 1.45793894 |
| native_effort | kev_trained_on_model_only_low → kev_trained_on_model_only_max | 65 | 49/45 | 9 | 8/7 | 0.48777490 / 1.20326054 |
| native_effort | laya_original_off_model_only_high → laya_original_off_model_only_low | 39 | 24/15 | 17 | 14/11 | 0.14756723 / 0.09762279 |
| native_effort | laya_original_off_model_only_high → laya_original_off_model_only_max | 40 | 25/22 | 9 | 8/7 | 0.09967304 / 0.20675639 |
| native_effort | laya_original_off_model_only_low → laya_original_off_model_only_max | 36 | 14/20 | 8 | 5/6 | 0.05327128 / 0.20219777 |
| native_effort | laya_original_on_model_only_high → laya_original_on_model_only_low | 36 | 18/14 | 12 | 9/9 | 0.07933176 / 0.06437866 |
| native_effort | laya_original_on_model_only_high → laya_original_on_model_only_max | 36 | 18/15 | 10 | 7/7 | 0.06155493 / 0.24158037 |
| native_effort | laya_original_on_model_only_low → laya_original_on_model_only_max | 38 | 16/18 | 9 | 6/6 | 0.04526463 / 0.21935646 |
| native_effort | laya_trained_off_model_only_high → laya_trained_off_model_only_low | 44 | 27/11 | 14 | 10/5 | 0.16993091 / 0.07734146 |
| native_effort | laya_trained_off_model_only_high → laya_trained_off_model_only_max | 37 | 23/23 | 7 | 5/6 | 0.05319704 / 0.10616001 |
| native_effort | laya_trained_off_model_only_low → laya_trained_off_model_only_max | 37 | 12/23 | 8 | 3/7 | 0.03653312 / 0.11810386 |
| native_effort | laya_trained_on_model_only_high → laya_trained_on_model_only_low | 36 | 19/17 | 13 | 9/8 | 0.07430051 / 0.04914636 |
| native_effort | laya_trained_on_model_only_high → laya_trained_on_model_only_max | 31 | 17/17 | 6 | 4/5 | 0.02353585 / 0.10993802 |
| native_effort | laya_trained_on_model_only_low → laya_trained_on_model_only_max | 32 | 15/18 | 7 | 4/5 | 0.07816059 / 0.14881487 |
| fixed_vs_router | glm_low → laya_original_off_model_only_low | 39 | 23/14 | 15 | 13/8 | 0.12048501 / 0.05534284 |
| fixed_vs_router | glm_low → laya_original_off_model_only_high | 43 | 25/25 | 14 | 14/12 | 0.10948467 / 0.15155643 |
| fixed_vs_router | glm_low → laya_original_off_model_only_max | 45 | 26/27 | 11 | 11/10 | 0.06112457 / 0.24459076 |
| fixed_vs_router | glm_low → laya_original_on_model_only_low | 40 | 25/16 | 10 | 8/9 | 0.10072038 / 0.04867473 |
| fixed_vs_router | glm_low → laya_original_on_model_only_high | 41 | 24/22 | 12 | 11/10 | 0.12788904 / 0.08004478 |
| fixed_vs_router | glm_low → laya_original_on_model_only_max | 43 | 26/20 | 9 | 8/6 | 0.08670468 / 0.20727087 |
| fixed_vs_router | glm_low → laya_trained_off_model_only_low | 43 | 27/13 | 13 | 12/6 | 0.14836450 / 0.06633588 |
| fixed_vs_router | glm_low → laya_trained_off_model_only_high | 43 | 26/23 | 13 | 11/9 | 0.18530743 / 0.35224659 |
| fixed_vs_router | glm_low → laya_trained_off_model_only_max | 47 | 27/27 | 11 | 9/8 | 0.09527452 / 0.17753246 |
| fixed_vs_router | glm_low → laya_trained_on_model_only_low | 41 | 27/16 | 14 | 13/8 | 0.11066502 / 0.05088584 |
| fixed_vs_router | glm_low → laya_trained_on_model_only_high | 38 | 25/21 | 11 | 10/8 | 0.08823407 / 0.04314608 |
| fixed_vs_router | glm_low → laya_trained_on_model_only_max | 42 | 23/23 | 8 | 8/6 | 0.06277511 / 0.13119777 |
| fixed_vs_router | glm_low → kev_original_off_model_only_low | 49 | 29/12 | 18 | 16/7 | 0.19943043 / 0.09734545 |
| fixed_vs_router | glm_low → kev_original_off_model_only_high | 49 | 30/25 | 18 | 16/14 | 0.18398479 / 0.13679858 |
| fixed_vs_router | glm_low → kev_original_off_model_only_max | 40 | 28/23 | 13 | 12/9 | 0.14197535 / 0.13016612 |
| fixed_vs_router | glm_low → kev_original_on_model_only_low | 50 | 31/14 | 15 | 14/9 | 0.15455554 / 0.04115970 |
| fixed_vs_router | glm_low → kev_original_on_model_only_high | 53 | 33/30 | 12 | 11/9 | 0.11412703 / 0.07390806 |
| fixed_vs_router | glm_low → kev_original_on_model_only_max | 46 | 32/29 | 16 | 14/13 | 0.14669710 / 0.13564124 |
| fixed_vs_router | glm_low → kev_trained_off_model_only_low | 71 | 36/50 | 33 | 20/24 | 1.17779555 / 2.07672560 |
| fixed_vs_router | glm_low → kev_trained_off_model_only_high | 69 | 37/49 | 31 | 19/21 | 1.17916565 / 2.87370680 |
| fixed_vs_router | glm_low → kev_trained_off_model_only_max | 62 | 35/42 | 22 | 15/17 | 0.58272252 / 3.81880390 |
| fixed_vs_router | glm_low → kev_trained_on_model_only_low | 70 | 35/47 | 12 | 9/11 | 0.21678749 / 0.50903010 |
| fixed_vs_router | glm_low → kev_trained_on_model_only_high | 67 | 35/50 | 14 | 11/13 | 0.23390914 / 0.68232840 |
| fixed_vs_router | glm_low → kev_trained_on_model_only_max | 59 | 32/41 | 9 | 8/8 | 0.08354726 / 1.29433656 |
| fixed_vs_router | luna_high → laya_original_off_model_only_low | 42 | 22/15 | 3 | 3/3 | 0.01446218 / 0.00368824 |
| fixed_vs_router | luna_high → laya_original_off_model_only_high | 46 | 26/28 | 3 | 3/3 | 0.01446218 / 0.00597012 |
| fixed_vs_router | luna_high → laya_original_off_model_only_max | 49 | 28/28 | 1 | 1/1 | 0.01148994 / 0.01794657 |
| fixed_vs_router | luna_high → laya_original_on_model_only_low | 42 | 24/17 | 3 | 3/3 | 0.01446218 / 0.00554765 |
| fixed_vs_router | luna_high → laya_original_on_model_only_high | 46 | 23/23 | 3 | 3/2 | 0.01446218 / 0.01072316 |
| fixed_vs_router | luna_high → laya_original_on_model_only_max | 47 | 25/21 | 1 | 1/1 | 0.00187274 / 0.01134179 |
| fixed_vs_router | luna_high → laya_trained_off_model_only_low | 48 | 27/13 | 3 | 3/2 | 0.01446218 / 0.00355368 |
| fixed_vs_router | luna_high → laya_trained_off_model_only_high | 48 | 24/27 | 2 | 2/2 | 0.01258944 / 0.00814146 |
| fixed_vs_router | luna_high → laya_trained_off_model_only_max | 50 | 26/29 | 1 | 1/1 | 0.00187274 / 0.01194385 |
| fixed_vs_router | luna_high → laya_trained_on_model_only_low | 45 | 23/18 | 2 | 2/1 | 0.00297224 / 0.00241099 |
| fixed_vs_router | luna_high → laya_trained_on_model_only_high | 42 | 24/23 | 2 | 2/2 | 0.00297224 / 0.00377197 |
| fixed_vs_router | luna_high → laya_trained_on_model_only_max | 44 | 27/24 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_high → kev_original_off_model_only_low | 55 | 27/13 | 2 | 2/2 | 0.00378666 / 0.00538690 |
| fixed_vs_router | luna_high → kev_original_off_model_only_high | 55 | 27/27 | 3 | 3/3 | 0.00565940 / 0.00857048 |
| fixed_vs_router | luna_high → kev_original_off_model_only_max | 42 | 23/24 | 1 | 1/1 | 0.00187274 / 0.00180800 |
| fixed_vs_router | luna_high → kev_original_on_model_only_low | 55 | 27/15 | 1 | 1/1 | 0.00187274 / 0.00171380 |
| fixed_vs_router | luna_high → kev_original_on_model_only_high | 57 | 27/31 | 1 | 1/1 | 0.00187274 / 0.00348850 |
| fixed_vs_router | luna_high → kev_original_on_model_only_max | 51 | 28/32 | 3 | 3/2 | 0.01446218 / 0.01173330 |
| fixed_vs_router | luna_high → kev_trained_off_model_only_low | 80 | 36/56 | 3 | 3/3 | 0.01446218 / 0.05154140 |
| fixed_vs_router | luna_high → kev_trained_off_model_only_high | 78 | 35/55 | 3 | 3/2 | 0.01446218 / 0.05637600 |
| fixed_vs_router | luna_high → kev_trained_off_model_only_max | 69 | 34/47 | 3 | 3/3 | 0.01446218 / 0.30960480 |
| fixed_vs_router | luna_high → kev_trained_on_model_only_low | 79 | 34/53 | 1 | 1/1 | 0.00187274 / 0.03532380 |
| fixed_vs_router | luna_high → kev_trained_on_model_only_high | 74 | 36/56 | 3 | 3/3 | 0.01446218 / 0.06776670 |
| fixed_vs_router | luna_high → kev_trained_on_model_only_max | 66 | 34/46 | 2 | 2/2 | 0.01336268 / 0.30910010 |
| fixed_vs_router | terra_high → laya_original_off_model_only_low | 42 | 32/15 | 14 | 13/8 | 1.04585300 / 0.04779351 |
| fixed_vs_router | terra_high → laya_original_off_model_only_high | 46 | 34/28 | 14 | 13/12 | 0.78581600 / 0.14788498 |
| fixed_vs_router | terra_high → laya_original_off_model_only_max | 49 | 38/28 | 9 | 9/8 | 0.49252440 / 0.20525116 |
| fixed_vs_router | terra_high → laya_original_on_model_only_low | 42 | 33/17 | 11 | 10/10 | 0.91177480 / 0.04976566 |
| fixed_vs_router | terra_high → laya_original_on_model_only_high | 46 | 34/23 | 12 | 11/9 | 0.84563560 / 0.08313901 |
| fixed_vs_router | terra_high → laya_original_on_model_only_max | 47 | 34/21 | 9 | 8/5 | 1.15485300 / 0.23135221 |
| fixed_vs_router | terra_high → laya_trained_off_model_only_low | 48 | 36/13 | 14 | 13/6 | 1.03596600 / 0.06577535 |
| fixed_vs_router | terra_high → laya_trained_off_model_only_high | 48 | 35/27 | 13 | 12/10 | 0.96069600 / 0.16472858 |
| fixed_vs_router | terra_high → laya_trained_off_model_only_max | 50 | 36/29 | 8 | 8/6 | 0.56663060 / 0.12141666 |
| fixed_vs_router | terra_high → laya_trained_on_model_only_low | 45 | 33/18 | 14 | 12/6 | 1.45456840 / 0.09184631 |
| fixed_vs_router | terra_high → laya_trained_on_model_only_high | 42 | 31/23 | 11 | 10/8 | 0.76604340 / 0.04221460 |
| fixed_vs_router | terra_high → laya_trained_on_model_only_max | 44 | 33/24 | 8 | 7/6 | 1.09001120 / 0.16772572 |
| fixed_vs_router | terra_high → kev_original_off_model_only_low | 55 | 39/13 | 17 | 14/6 | 1.80001040 / 0.09438181 |
| fixed_vs_router | terra_high → kev_original_off_model_only_high | 55 | 39/27 | 17 | 14/13 | 1.79134080 / 0.14534996 |
| fixed_vs_router | terra_high → kev_original_off_model_only_max | 42 | 32/24 | 11 | 10/7 | 1.41500920 / 0.13488274 |
| fixed_vs_router | terra_high → kev_original_on_model_only_low | 55 | 41/15 | 14 | 12/7 | 1.67018820 / 0.04644650 |
| fixed_vs_router | terra_high → kev_original_on_model_only_high | 57 | 41/31 | 11 | 9/8 | 1.35389240 / 0.13928944 |
| fixed_vs_router | terra_high → kev_original_on_model_only_max | 51 | 40/32 | 15 | 13/11 | 1.57049720 / 0.12311584 |
| fixed_vs_router | terra_high → kev_trained_off_model_only_low | 80 | 58/56 | 29 | 24/24 | 2.22541560 / 1.59599940 |
| fixed_vs_router | terra_high → kev_trained_off_model_only_high | 78 | 57/55 | 25 | 21/18 | 2.07507000 / 1.54527020 |
| fixed_vs_router | terra_high → kev_trained_off_model_only_max | 69 | 53/47 | 21 | 17/16 | 1.86411660 / 3.16892790 |
| fixed_vs_router | terra_high → kev_trained_on_model_only_low | 79 | 57/53 | 12 | 11/11 | 1.37450900 / 0.61106270 |
| fixed_vs_router | terra_high → kev_trained_on_model_only_high | 74 | 55/56 | 15 | 14/15 | 1.03117900 / 0.67982400 |
| fixed_vs_router | terra_high → kev_trained_on_model_only_max | 66 | 51/46 | 11 | 11/10 | 0.75399080 / 1.48863806 |
| fixed_vs_router | glm_high → laya_original_off_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00138287 |
| fixed_vs_router | glm_high → laya_original_off_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00255135 |
| fixed_vs_router | glm_high → laya_original_off_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_original_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00262470 |
| fixed_vs_router | glm_high → laya_original_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00166075 |
| fixed_vs_router | glm_high → laya_original_on_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.01134179 |
| fixed_vs_router | glm_high → laya_trained_off_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00127141 |
| fixed_vs_router | glm_high → laya_trained_off_model_only_high | 1 | 1/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → laya_trained_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.01194385 |
| fixed_vs_router | glm_high → laya_trained_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00143242 |
| fixed_vs_router | glm_high → laya_trained_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00259735 |
| fixed_vs_router | glm_high → laya_trained_on_model_only_max | 1 | 1/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → kev_original_off_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | glm_high → kev_original_off_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00186484 |
| fixed_vs_router | glm_high → kev_original_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00180800 |
| fixed_vs_router | glm_high → kev_original_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00171380 |
| fixed_vs_router | glm_high → kev_original_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00348850 |
| fixed_vs_router | glm_high → kev_original_on_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.00410170 |
| fixed_vs_router | glm_high → kev_trained_off_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.01318740 |
| fixed_vs_router | glm_high → kev_trained_off_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.01590660 |
| fixed_vs_router | glm_high → kev_trained_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.12910040 |
| fixed_vs_router | glm_high → kev_trained_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.03532380 |
| fixed_vs_router | glm_high → kev_trained_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.03429790 |
| fixed_vs_router | glm_high → kev_trained_on_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02341415 / 0.21456160 |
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
| fixed_vs_router | luna_low → laya_original_off_model_only_max | 1 | 0/1 | 1 | 0/1 | 0.00459038 / 0.01794657 |
| fixed_vs_router | luna_low → laya_original_on_model_only_low | 2 | 1/2 | 2 | 1/2 | 0.00584564 / 0.00432028 |
| fixed_vs_router | luna_low → laya_original_on_model_only_high | 2 | 1/1 | 2 | 1/1 | 0.00584564 / 0.00884055 |
| fixed_vs_router | luna_low → laya_original_on_model_only_max | 2 | 1/1 | 1 | 1/1 | 0.00125526 / 0.01134179 |
| fixed_vs_router | luna_low → laya_trained_off_model_only_low | 2 | 1/1 | 2 | 1/1 | 0.00584564 / 0.00234565 |
| fixed_vs_router | luna_low → laya_trained_off_model_only_high | 2 | 1/2 | 1 | 0/1 | 0.00459038 / 0.00624260 |
| fixed_vs_router | luna_low → laya_trained_off_model_only_max | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.01194385 |
| fixed_vs_router | luna_low → laya_trained_on_model_only_low | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00143242 |
| fixed_vs_router | luna_low → laya_trained_on_model_only_high | 2 | 1/2 | 1 | 1/1 | 0.00125526 / 0.00259735 |
| fixed_vs_router | luna_low → laya_trained_on_model_only_max | 2 | 1/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_low → kev_original_off_model_only_low | 1 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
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
| fixed_vs_router | luna_max → laya_original_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.02706230 / 0.01794657 |
| fixed_vs_router | luna_max → laya_original_on_model_only_low | 2 | 2/2 | 2 | 2/2 | 0.03233184 / 0.00432028 |
| fixed_vs_router | luna_max → laya_original_on_model_only_high | 2 | 2/1 | 2 | 2/1 | 0.03233184 / 0.00884055 |
| fixed_vs_router | luna_max → laya_original_on_model_only_max | 2 | 2/1 | 1 | 1/1 | 0.00526954 / 0.01134179 |
| fixed_vs_router | luna_max → laya_trained_off_model_only_low | 2 | 2/1 | 2 | 2/1 | 0.03233184 / 0.00234565 |
| fixed_vs_router | luna_max → laya_trained_off_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.02706230 / 0.00624260 |
| fixed_vs_router | luna_max → laya_trained_off_model_only_max | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.01194385 |
| fixed_vs_router | luna_max → laya_trained_on_model_only_low | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00143242 |
| fixed_vs_router | luna_max → laya_trained_on_model_only_high | 2 | 2/2 | 1 | 1/1 | 0.00526954 / 0.00259735 |
| fixed_vs_router | luna_max → laya_trained_on_model_only_max | 2 | 2/2 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_max → kev_original_off_model_only_low | 1 | 1/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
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
| fixed_vs_router | luna_xhigh → laya_original_off_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00138287 |
| fixed_vs_router | luna_xhigh → laya_original_off_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00255135 |
| fixed_vs_router | luna_xhigh → laya_original_off_model_only_max | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → laya_original_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00262470 |
| fixed_vs_router | luna_xhigh → laya_original_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00166075 |
| fixed_vs_router | luna_xhigh → laya_original_on_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.01134179 |
| fixed_vs_router | luna_xhigh → laya_trained_off_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00127141 |
| fixed_vs_router | luna_xhigh → laya_trained_off_model_only_high | 1 | 1/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → laya_trained_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.01194385 |
| fixed_vs_router | luna_xhigh → laya_trained_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00143242 |
| fixed_vs_router | luna_xhigh → laya_trained_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00259735 |
| fixed_vs_router | luna_xhigh → laya_trained_on_model_only_max | 1 | 1/1 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → kev_original_off_model_only_low | 0 | 0/0 | 0 | 0/0 | UNKNOWN / UNKNOWN |
| fixed_vs_router | luna_xhigh → kev_original_off_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00186484 |
| fixed_vs_router | luna_xhigh → kev_original_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00180800 |
| fixed_vs_router | luna_xhigh → kev_original_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00171380 |
| fixed_vs_router | luna_xhigh → kev_original_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00348850 |
| fixed_vs_router | luna_xhigh → kev_original_on_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.00410170 |
| fixed_vs_router | luna_xhigh → kev_trained_off_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.01318740 |
| fixed_vs_router | luna_xhigh → kev_trained_off_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.01590660 |
| fixed_vs_router | luna_xhigh → kev_trained_off_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.12910040 |
| fixed_vs_router | luna_xhigh → kev_trained_on_model_only_low | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.03532380 |
| fixed_vs_router | luna_xhigh → kev_trained_on_model_only_high | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.03429790 |
| fixed_vs_router | luna_xhigh → kev_trained_on_model_only_max | 1 | 1/1 | 1 | 1/1 | 0.00246240 / 0.21456160 |

## 实际Router动作

以下登记实际选中模型及请求Native Effort；Model-only组固定档位、只选择模型。教师短评输入Router，不直接写入执行模型消息。

- laya_original_off_model_only_low: `{"glm-5.3-flash:low": 325, "gpt-6-luna:low": 539}`
- laya_original_off_model_only_high: `{"glm-5.3-flash:high": 344, "gpt-6-luna:high": 723}`
- laya_original_off_model_only_max: `{"glm-5.3-flash:max": 1247, "gpt-6-luna:max": 259}`
- laya_original_on_model_only_low: `{"glm-5.3-flash:low": 326, "gpt-6-luna:low": 493}`
- laya_original_on_model_only_high: `{"glm-5.3-flash:high": 196, "gpt-6-luna:high": 769}`
- laya_original_on_model_only_max: `{"glm-5.3-flash:max": 1124, "gpt-6-luna:max": 229}`
- laya_trained_off_model_only_low: `{"glm-5.3-flash:low": 286, "gpt-6-luna:low": 526}`
- laya_trained_off_model_only_high: `{"glm-5.3-flash:high": 269, "gpt-6-luna:high": 715}`
- laya_trained_off_model_only_max: `{"glm-5.3-flash:max": 1292, "gpt-6-luna:max": 227}`
- laya_trained_on_model_only_low: `{"glm-5.3-flash:low": 295, "gpt-6-luna:low": 454}`
- laya_trained_on_model_only_high: `{"glm-5.3-flash:high": 245, "gpt-6-luna:high": 719}`
- laya_trained_on_model_only_max: `{"glm-5.3-flash:max": 1053, "gpt-6-luna:max": 231}`
- kev_original_off_model_only_low: `{"gpt-6-luna:low": 735}`
- kev_original_off_model_only_high: `{"gpt-6-luna:high": 919}`
- kev_original_off_model_only_max: `{"gpt-6-luna:max": 970}`
- kev_original_on_model_only_low: `{"gpt-6-luna:low": 798}`
- kev_original_on_model_only_high: `{"gpt-6-luna:high": 1039}`
- kev_original_on_model_only_max: `{"gpt-6-luna:max": 894}`
- kev_trained_off_model_only_low: `{"gpt-6.1-terra:low": 1268, "gpt-6-luna:low": 5}`
- kev_trained_off_model_only_high: `{"gpt-6.1-terra:high": 1381, "gpt-6-luna:high": 19}`
- kev_trained_off_model_only_max: `{"gpt-6.1-terra:max": 1962, "gpt-6-luna:max": 39}`
- kev_trained_on_model_only_low: `{"gpt-6.1-terra:low": 1278, "gpt-6-luna:low": 11}`
- kev_trained_on_model_only_high: `{"gpt-6.1-terra:high": 1343, "gpt-6-luna:high": 18}`
- kev_trained_on_model_only_max: `{"gpt-6.1-terra:max": 1893, "gpt-6-luna:max": 45}`
