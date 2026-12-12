# RQ4 真实公开结果

reward 沿正式 CSV：有效 0/1 与缺分分列；official_reward 保留原官方分数。
请求、选择、费用及路由耗时包含原 CSV 累计的全部尝试；不新增 Trial。
对照只使用双方同题同 seed 有效且档位比较可用的位置；费用另取双方费用齐全子集。
各批及对照保留各自任务、权重和协议；跨表重复位置不可相加。
旧 SYNTHETIC 数值由真实汇总替换；空字段保留为空。

## 来源

| run_id | positions | ended | running | not_started | unavailable | valid_reward_1 | valid_reward_0 | missing_reward | per_episode_mtime |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 2136 | 2136 | 0 | 0 | 0 | 753 | 602 | 781 | 2026-12-11T13:06:45+08:00 |
| 20261112-v9-joint-paired | 957 | 957 | 0 | 0 | 0 | 311 | 213 | 433 | 2026-12-12T08:43:44+08:00 |
| 20261108-v9-rq1-glm | 1513 | 1513 | 0 | 0 | 0 | 514 | 545 | 454 | 2026-12-12T07:41:28+08:00 |
| 20261111-v9-joint-followup | 54 | 54 | 0 | 0 | 0 | 46 | 5 | 3 | 2026-12-05T08:32:45.649071+08:00 |
| 20261206-v9-rq3-subtask | 8 | 8 | 0 | 0 | 0 | 8 | 0 | 0 | 2026-12-10T07:13:28+08:00 |
| 20261206-v9-rq3-subtask-kev-cpu | 8 | 8 | 0 | 0 | 0 | 8 | 0 | 0 | 2026-12-10T13:31:56+08:00 |
| 20261207-v9-rq4-effort-only | 8 | 8 | 0 | 0 | 0 | 4 | 0 | 4 | 2026-12-07T16:10:25+08:00 |
| 20261207-v9-rq4-effort-only-kev-cpu | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 2026-12-07T17:28:25+08:00 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 2026-12-07T21:38:06.490460+08:00 |
| 20261207-v9-rq4-info-only | 12 | 12 | 0 | 0 | 0 | 11 | 1 | 0 | 2026-12-09T03:42:32+08:00 |
| 20261210-v9-rq2-rq4-followup | 40 | 40 | 0 | 0 | 0 | 37 | 1 | 2 | 2026-12-11T04:57:26+08:00 |
| 20261210-v9-rq4-teacher-summary | 8 | 8 | 0 | 0 | 0 | 8 | 0 | 0 | 2026-12-10T10:31:56+08:00 |
| 20261210-v9-rq4-supervision | 26 | 26 | 0 | 0 | 0 | 20 | 4 | 2 | 2026-12-11T07:19:16+08:00 |
| 20261210-v9-rq2-actions | 12 | 12 | 0 | 0 | 0 | 10 | 0 | 2 | 2026-12-11T04:05:32+08:00 |
| 20261210-v9-rq3-seed44 | 12 | 12 | 0 | 0 | 0 | 12 | 0 | 0 | 2026-12-11T04:06:23+08:00 |
| 20261211-v9-rq1-simple-controls | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 2026-12-11T05:59:01+08:00 |

## 输入

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261111-v9-joint-followup | 11 | laya_trained_on | laya_trained_without_T | 2 | 2 | 2 | 2 | 2 | 0.02466572 | 0.0287939 | 93.31192777 | 12.91740042 |
| 20261111-v9-joint-followup | 12 | laya_trained_on | laya_trained_without_M | 2 | 2 | 2 | 2 | 2 | 0.02466572 | 0.0292593 | 93.31192777 | 12.65677557 |
| 20261111-v9-joint-followup | 13 | laya_trained_on | laya_trained_without_H | 2 | 2 | 2 | 2 | 1 | 0.0168728 | 0.02182617 | 93.31192777 | 42.67479122 |
| 20261111-v9-joint-followup | 16 | kev_trained_on | kev_trained_without_T | 2 | 2 | 2 | 2 | 2 | 0.0318371 | 0.0258835 | 139.74823989 | 125.7577437 |
| 20261111-v9-joint-followup | 17 | kev_trained_on | kev_trained_without_M | 1 | 2 | 1 | 1 | 1 | 0.0217897 | 0.00568519 | 89.5975646 | 110.88182323 |
| 20261111-v9-joint-followup | 18 | kev_trained_on | kev_trained_without_H | 2 | 2 | 2 | 2 | 2 | 0.0318371 | 0.0265662 | 139.74823989 | 122.94066327 |
| 20261207-v9-rq4-info-only | 1 | laya_trained_off | laya_trained_T_only | 2 | 2 | 2 | 2 | 2 | 0.14018755 | 0.0523192 | 25.48611276 | 28.38904102 |
| 20261207-v9-rq4-info-only | 2 | laya_trained_off | laya_trained_M_only | 2 | 2 | 2 | 1 | 2 | 0.14018755 | 0.05100165 | 25.48611276 | 36.49325077 |
| 20261207-v9-rq4-info-only | 3 | laya_trained_off | laya_trained_H_only | 2 | 2 | 2 | 2 | 2 | 0.14018755 | 0.0522072 | 25.48611276 | 12.32896828 |
| 20261207-v9-rq4-info-only | 4 | kev_trained_off | kev_trained_T_only | 2 | 2 | 2 | 2 | 2 | 0.0455176 | 0.03442877 | 1477.89097233 | 225.12137475 |
| 20261207-v9-rq4-info-only | 5 | kev_trained_off | kev_trained_M_only | 2 | 2 | 2 | 2 | 2 | 0.0455176 | 0.0558794 | 1477.89097233 | 90.72638398 |
| 20261207-v9-rq4-info-only | 6 | kev_trained_off | kev_trained_H_only | 2 | 2 | 2 | 2 | 0 |  |  | 1477.89097233 | 146.64347485 |
| 20261210-v9-rq2-rq4-followup | 1 | laya_trained_off | laya_trained_T_only | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.0127734 | 83.93022485 | 17.26879141 |
| 20261210-v9-rq2-rq4-followup | 2 | laya_trained_off | laya_trained_M_only | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.00918798 | 83.93022485 | 27.51008958 |
| 20261210-v9-rq2-rq4-followup | 3 | laya_trained_off | laya_trained_H_only | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.0161522 | 83.93022485 | 9.11710305 |
| 20261210-v9-rq2-rq4-followup | 8 | kev_trained_off | kev_trained_T_only | 2 | 2 | 2 | 2 | 1 | 0.0269944 | 0.00735523 | 137.45826312 | 218.94847183 |
| 20261210-v9-rq2-rq4-followup | 9 | kev_trained_off | kev_trained_M_only | 2 | 2 | 2 | 2 | 2 | 0.0535598 | 0.0471634 | 137.45826312 | 118.8468188 |
| 20261210-v9-rq2-rq4-followup | 10 | kev_trained_off | kev_trained_H_only | 2 | 2 | 2 | 2 | 0 |  |  | 137.45826312 | 138.32800979 |

## 训练版本

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 17 | laya_original_off | laya_trained_off | 11 | 89 | 7 | 8 | 6 | 0.2087087 | 0.41563877 | 863.21898159 | 204.76690494 |
| 20261112-v9-model-only | 18 | laya_original_on | laya_trained_on | 9 | 89 | 4 | 7 | 3 | 0.035576 | 0.02686372 | 749.34828079 | 167.46765453 |
| 20261112-v9-model-only | 19 | kev_original_off | kev_trained_off | 35 | 89 | 19 | 26 | 29 | 0.16901328 | 1.45753554 | 5224.17297991 | 5836.82522764 |
| 20261112-v9-model-only | 20 | kev_original_on | kev_trained_on | 34 | 89 | 16 | 26 | 6 | 0.03270502 | 0.27562508 | 6499.84598586 | 5061.25256886 |
| 20261112-v9-model-only | 21 | laya_original_off_model_only_high | laya_trained_off_model_only_high | 40 | 89 | 26 | 23 | 12 | 0.12355054 | 0.15023028 | 1268.3585517 | 756.64409738 |
| 20261112-v9-model-only | 22 | laya_original_on_model_only_high | laya_trained_on_model_only_high | 38 | 89 | 21 | 18 | 9 | 0.0559834 | 0.05650303 | 2110.81923648 | 606.93159321 |
| 20261112-v9-model-only | 23 | kev_original_off_model_only_high | kev_trained_off_model_only_high | 54 | 89 | 28 | 40 | 18 | 0.15584306 | 1.2632152 | 9831.62851316 | 12512.37645855 |
| 20261112-v9-model-only | 24 | kev_original_on_model_only_high | kev_trained_on_model_only_high | 52 | 89 | 29 | 39 | 8 | 0.0570122 | 0.3280408 | 9318.78290002 | 13617.29627456 |
| 20261112-v9-model-only | 25 | laya_original_off_model_only_low | laya_trained_off_model_only_low | 39 | 89 | 15 | 12 | 14 | 0.0681493 | 0.05659337 | 2168.41964949 | 4079.25051974 |
| 20261112-v9-model-only | 26 | laya_original_on_model_only_low | laya_trained_on_model_only_low | 38 | 89 | 16 | 16 | 10 | 0.04734888 | 0.03517038 | 3952.18192664 | 1415.6623554 |
| 20261112-v9-model-only | 27 | kev_original_off_model_only_low | kev_trained_off_model_only_low | 56 | 89 | 15 | 41 | 20 | 0.11252502 | 1.3981686 | 14443.10724792 | 10678.29683082 |
| 20261112-v9-model-only | 28 | kev_original_on_model_only_low | kev_trained_on_model_only_low | 55 | 89 | 17 | 39 | 10 | 0.03066678 | 0.5348308 | 10052.33508919 | 11937.88229314 |
| 20261112-v9-model-only | 29 | laya_original_off_model_only_max | laya_trained_off_model_only_max | 40 | 89 | 24 | 25 | 5 | 0.11812642 | 0.07792263 | 4944.47104353 | 2509.44326566 |
| 20261112-v9-model-only | 30 | laya_original_on_model_only_max | laya_trained_on_model_only_max | 36 | 89 | 18 | 19 | 6 | 0.15511911 | 0.12221184 | 5105.52337549 | 4222.43469756 |
| 20261112-v9-model-only | 31 | kev_original_off_model_only_max | kev_trained_off_model_only_max | 38 | 89 | 24 | 23 | 10 | 0.13292634 | 1.9096446 | 8130.86221981 | 13039.79991046 |
| 20261112-v9-model-only | 32 | kev_original_on_model_only_max | kev_trained_on_model_only_max | 45 | 89 | 28 | 33 | 10 | 0.0827347 | 1.44001722 | 10210.79616033 | 13164.56532277 |
| 20261112-v9-joint-paired | 5 | laya_original_off | laya_trained_off | 12 | 89 | 8 | 9 | 6 | 0.2087087 | 0.41563877 | 906.67211573 | 218.89575306 |
| 20261112-v9-joint-paired | 6 | laya_original_on | laya_trained_on | 10 | 89 | 5 | 8 | 3 | 0.035576 | 0.02686372 | 758.04891467 | 177.38848281 |
| 20261112-v9-joint-paired | 7 | kev_original_off | kev_trained_off | 36 | 89 | 19 | 26 | 29 | 0.16901328 | 1.45753554 | 5329.50758162 | 5916.26185527 |
| 20261112-v9-joint-paired | 8 | kev_original_on | kev_trained_on | 35 | 89 | 16 | 27 | 6 | 0.03270502 | 0.27562508 | 6566.04005058 | 5138.27474766 |
| 20261108-v9-rq1-glm | 5 | laya_original_off | laya_trained_off | 19 | 89 | 12 | 11 | 6 | 0.07787562 | 0.09658031 | 1869.35854556 | 460.646799 |
| 20261108-v9-rq1-glm | 6 | laya_original_on | laya_trained_on | 16 | 89 | 9 | 7 | 4 | 0.07499469 | 0.12199358 | 518.317616 | 531.51236548 |
| 20261108-v9-rq1-glm | 7 | kev_original_off | kev_trained_off | 31 | 89 | 9 | 24 | 15 | 0.05303638 | 2.2504176 | 4452.21378858 | 9767.0760047 |
| 20261108-v9-rq1-glm | 8 | kev_original_on | kev_trained_on | 36 | 89 | 18 | 28 | 16 | 0.06056846 | 2.02804576 | 7765.17725007 | 10839.1908946 |
| 20261111-v9-joint-followup | 5 | laya_original_off | laya_trained_off | 2 | 2 | 2 | 2 | 1 | 0.02697344 | 0.01114295 | 51.86429883 | 30.13788751 |
| 20261111-v9-joint-followup | 6 | laya_original_on | laya_trained_on | 2 | 2 | 2 | 2 | 2 | 0.033378 | 0.02466572 | 27.87098366 | 93.31192777 |
| 20261111-v9-joint-followup | 7 | kev_original_off | kev_trained_off | 2 | 2 | 1 | 2 | 1 | 0.00152466 | 0.0154708 | 197.32804872 | 184.58347157 |
| 20261111-v9-joint-followup | 8 | kev_original_on | kev_trained_on | 2 | 2 | 1 | 2 | 2 | 0.0030061 | 0.0318371 | 122.05339282 | 139.74823989 |

## S1/S2/S3同父监督对照

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum | requested_optimizer_updates | left_optimizer_steps | right_optimizer_steps | left_optimizer_steps_field | right_optimizer_steps_field | left_training_source | right_training_source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261210-v9-rq4-supervision | 1 | laya_trained_off | laya_supervision_S1 | 2 | 2 | 2 | 2 | 0 |  |  | 83.93022485 | 38.92131916 | 18 | 18 | 18 | optimizer_steps | optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S1.json |
| 20261210-v9-rq4-supervision | 2 | laya_trained_off | laya_supervision_S2 | 2 | 2 | 2 | 2 | 0 |  |  | 83.93022485 | 51.77946067 | 18 | 18 | 18 | optimizer_steps | optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S2.json |
| 20261210-v9-rq4-supervision | 3 | laya_trained_off | laya_supervision_S3 | 2 | 2 | 2 | 1 | 0 |  |  | 83.93022485 | 51.49531579 | 18 | 18 | 18 | optimizer_steps | optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S3.json |
| 20261210-v9-rq4-supervision | 4 | laya_trained_off | laya_supervision_S1_S2 | 2 | 2 | 2 | 2 | 0 |  |  | 83.93022485 | 32.54197663 | 18 | 18 | 18 | optimizer_steps | optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S1_S2.json |
| 20261210-v9-rq4-supervision | 5 | laya_trained_off | laya_supervision_S1_S3 | 2 | 2 | 2 | 2 | 0 |  |  | 83.93022485 | 41.40318738 | 18 | 18 | 18 | optimizer_steps | optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S1_S3.json |
| 20261210-v9-rq4-supervision | 6 | laya_trained_off | laya_supervision_S2_S3 | 2 | 2 | 2 | 2 | 0 |  |  | 83.93022485 | 45.61047574 | 18 | 18 | 18 | optimizer_steps | optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S2_S3.json |
| 20261210-v9-rq4-supervision | 7 | kev_supervision_full | kev_supervision_S1 | 2 | 2 | 2 | 2 | 0 |  |  | 143.71964013 | 159.03787672 | 18 | 18 | 18 | optimizer_steps | native_metrics.optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1.json |
| 20261210-v9-rq4-supervision | 8 | kev_supervision_full | kev_supervision_S2 | 2 | 2 | 2 | 0 | 2 | 0.0617528 | 0.00540813 | 143.71964013 | 194.60330607 | 18 | 18 | 18 | optimizer_steps | native_metrics.optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S2.json |
| 20261210-v9-rq4-supervision | 9 | kev_supervision_full | kev_supervision_S3 | 2 | 2 | 2 | 1 | 1 | 0.0520348 | 0.00195086 | 143.71964013 | 194.27990193 | 18 | 18 | 18 | optimizer_steps | native_metrics.optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S3.json |
| 20261210-v9-rq4-supervision | 10 | kev_supervision_full | kev_supervision_S1_S2 | 2 | 2 | 2 | 2 | 2 | 0.0617528 | 0.01144948 | 143.71964013 | 170.51249164 | 18 | 18 | 18 | optimizer_steps | native_metrics.optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1_S2.json |
| 20261210-v9-rq4-supervision | 11 | kev_supervision_full | kev_supervision_S1_S3 | 2 | 2 | 2 | 2 | 1 | 0.009718 | 0.01785546 | 143.71964013 | 216.51783869 | 18 | 18 | 18 | optimizer_steps | native_metrics.optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1_S3.json |
| 20261210-v9-rq4-supervision | 12 | kev_supervision_full | kev_supervision_S2_S3 | 0 | 2 | 0 | 0 | 0 |  |  |  |  | 18 | 18 | 18 | optimizer_steps | native_metrics.optimizer_steps | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S2_S3.json |

## 监督训练次数与独立验证

| source_batch | recorded_attempts | new_successful_runs | failed_attempts | reused_full_groups | independent_joint_validation_rows | source |
| --- | --- | --- | --- | --- | --- | --- |
| 20261210-v9-rq4-supervision | 15 | 12 | 1 | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/analysis/supervision_training.json |

## 当前官方监督评测范围

| source_batch | strategy_id | family | supervision_groups | checkpoint | positions | task_ids | seeds | status_counts | scored_positions | independent_joint_validation_rows | source_csv |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261210-v9-rq4-supervision | laya_supervision_S1 | laya | ['S1'] | /home/syy/路由/runs/RQ4-S1-LAYA-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | laya_supervision_S2 | laya | ['S2'] | /home/syy/路由/runs/RQ4-S2-LAYA-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | laya_supervision_S3 | laya | ['S3'] | /home/syy/路由/runs/RQ4-S3-LAYA-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | laya_supervision_S1_S2 | laya | ['S1', 'S2'] | /home/syy/路由/runs/RQ4-S1_S2-LAYA-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | laya_supervision_S1_S3 | laya | ['S1', 'S3'] | /home/syy/路由/runs/RQ4-S1_S3-LAYA-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | laya_supervision_S2_S3 | laya | ['S2', 'S3'] | /home/syy/路由/runs/RQ4-S2_S3-LAYA-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_S1 | kev | ['S1'] | /home/syy/路由/runs/RQ4-S1-KEV-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'EVALUATED': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_S2 | kev | ['S2'] | /home/syy/路由/runs/RQ4-S2-KEV-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'EVALUATED': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_S3 | kev | ['S3'] | /home/syy/路由/runs/RQ4-S3-KEV-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'EVALUATED': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_S1_S2 | kev | ['S1', 'S2'] | /home/syy/路由/runs/RQ4-S1_S2-KEV-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'EVALUATED': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_S1_S3 | kev | ['S1', 'S3'] | /home/syy/路由/runs/RQ4-S1_S3-KEV-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'EVALUATED': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_S2_S3 | kev | ['S2', 'S3'] | /home/syy/路由/runs/RQ4-S2_S3-KEV-18U | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'PARTIAL': 2} | 0 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |
| 20261210-v9-rq4-supervision | kev_supervision_full | kev | ['S1', 'S2', 'S3'] | /home/syy/路由/runs/V9-K3-GLM-KEV-20261111 | 2 | ['openssl-selfsigned-cert', 'regex-log'] | [44] | {'EVALUATED': 2} | 2 | 0 | our-project/results/benchmark/rq1/terminal-bench-2.0/20261210-v9-rq4-supervision/metrics/per_episode.csv |

## 逐次训练证据（含历史失败与完整组复用）

| source_batch | family | groups | exit_code | reused_full_group | requested_optimizer_updates | actual_optimizer_steps | actual_optimizer_steps_field | optimizer_steps_source | requested_rows | actual_training_records | actual_training_records_field | independent_joint_validation_rows | checkpoint | source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261210-v9-rq4-supervision | kev | ['S1'] | 0 |  | 18 | 18 | native_metrics.optimizer_steps |  | 18 | 18 | native_metrics.records_seen | 0 | /home/syy/路由/runs/RQ4-S1-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1.json |
| 20261210-v9-rq4-supervision | kev | ['S1', 'S2'] | 0 |  | 18 | 18 | native_metrics.optimizer_steps | ORIGINAL_TRAINER_METRICS | 18 | 18 | native_metrics.records_seen | 0 | /home/syy/路由/runs/RQ4-S1_S2-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1_S2.json |
| 20261210-v9-rq4-supervision | kev | ['S1', 'S3'] | 0 |  | 18 | 18 | native_metrics.optimizer_steps |  | 18 | 18 | native_metrics.records_seen | 0 | /home/syy/路由/runs/RQ4-S1_S3-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1_S3.json |
| 20261210-v9-rq4-supervision | kev | ['S1'] | 2 |  | 18 |  |  |  | 18 |  |  | 0 | /home/syy/路由/runs/RQ4-S1-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S1_previous_attempt.json |
| 20261210-v9-rq4-supervision | kev | ['S2'] | 0 |  | 18 | 18 | native_metrics.optimizer_steps | ORIGINAL_TRAINER_METRICS | 18 | 18 | native_metrics.records_seen | 0 | /home/syy/路由/runs/RQ4-S2-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S2.json |
| 20261210-v9-rq4-supervision | kev | ['S2', 'S3'] | 0 |  | 18 | 18 | native_metrics.optimizer_steps |  | 18 | 18 | native_metrics.records_seen | 0 | /home/syy/路由/runs/RQ4-S2_S3-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S2_S3.json |
| 20261210-v9-rq4-supervision | kev | ['S3'] | 0 |  | 18 | 18 | native_metrics.optimizer_steps | ORIGINAL_TRAINER_METRICS | 18 | 18 | native_metrics.records_seen | 0 | /home/syy/路由/runs/RQ4-S3-KEV-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/kev_S3.json |
| 20261210-v9-rq4-supervision | laya | ['S1'] | 0 |  | 18 | 18 | optimizer_steps | ORIGINAL_TRAINER_LOG | 18 | 18 | train_items | 0 | /home/syy/路由/runs/RQ4-S1-LAYA-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S1.json |
| 20261210-v9-rq4-supervision | laya | ['S1', 'S2'] | 0 |  | 18 | 18 | optimizer_steps | ORIGINAL_TRAINER_LOG | 18 | 18 | train_items | 0 | /home/syy/路由/runs/RQ4-S1_S2-LAYA-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S1_S2.json |
| 20261210-v9-rq4-supervision | laya | ['S1', 'S3'] | 0 |  | 18 | 18 | optimizer_steps | ORIGINAL_TRAINER_LOG | 18 | 18 | train_items | 0 | /home/syy/路由/runs/RQ4-S1_S3-LAYA-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S1_S3.json |
| 20261210-v9-rq4-supervision | laya | ['S2'] | 0 |  | 18 | 18 | optimizer_steps | ORIGINAL_TRAINER_LOG | 18 | 18 | train_items | 0 | /home/syy/路由/runs/RQ4-S2-LAYA-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S2.json |
| 20261210-v9-rq4-supervision | laya | ['S2', 'S3'] | 0 |  | 18 | 18 | optimizer_steps | ORIGINAL_TRAINER_LOG | 18 | 18 | train_items | 0 | /home/syy/路由/runs/RQ4-S2_S3-LAYA-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S2_S3.json |
| 20261210-v9-rq4-supervision | laya | ['S3'] | 0 |  | 18 | 18 | optimizer_steps | ORIGINAL_TRAINER_LOG | 18 | 18 | train_items | 0 | /home/syy/路由/runs/RQ4-S3-LAYA-18U | our-project/results/iterations/20261210-v9-rq4-supervision/training/laya_S3.json |
| 20261210-v9-rq4-supervision | laya | ['S1', 'S2', 'S3'] |  | True |  | 18 | optimizer_steps | Original Trainer logged 18 optimizer updates, steps 1 through 18 |  | 18 | train_items |  |  | our-project/results/iterations/20261111-v9-rq4-joint/laya_training.json |
| 20261210-v9-rq4-supervision | kev | ['S1', 'S2', 'S3'] |  | True |  | 18 | optimizer_steps |  |  | 18 | records_seen |  | runs/V9-K3-GLM-KEV-20261111 | our-project/results/iterations/20261111-v9-rq4-joint/kev_training.json |

## 教师

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 1 | laya_original_off | laya_original_on | 8 | 89 | 5 | 5 | 4 | 0.066371 | 0.05675845 | 772.28240618 | 767.70258636 |
| 20261112-v9-model-only | 2 | laya_trained_off | laya_trained_on | 12 | 89 | 8 | 9 | 4 | 0.03983676 | 0.03845006 | 184.36247032 | 656.51597474 |
| 20261112-v9-model-only | 3 | kev_original_off | kev_original_on | 30 | 89 | 16 | 14 | 11 | 0.0556254 | 0.06082787 | 4525.1927466 | 4623.38079803 |
| 20261112-v9-model-only | 4 | kev_trained_off | kev_trained_on | 73 | 89 | 55 | 49 | 16 | 0.77648032 | 0.67823773 | 12101.03677252 | 12098.88543331 |
| 20261112-v9-model-only | 5 | laya_original_off_model_only_high | laya_original_on_model_only_high | 39 | 89 | 25 | 21 | 14 | 0.17783724 | 0.0968622 | 1288.01736455 | 659.07927876 |
| 20261112-v9-model-only | 6 | laya_trained_off_model_only_high | laya_trained_on_model_only_high | 39 | 89 | 24 | 20 | 9 | 0.05737206 | 0.02962023 | 1882.00918575 | 619.56360477 |
| 20261112-v9-model-only | 7 | kev_original_off_model_only_high | kev_original_on_model_only_high | 51 | 89 | 28 | 29 | 16 | 0.10207932 | 0.17348474 | 13464.43872715 | 13121.1298555 |
| 20261112-v9-model-only | 8 | kev_trained_off_model_only_high | kev_trained_on_model_only_high | 74 | 89 | 54 | 55 | 19 | 1.2019421 | 0.9085329 | 18365.72808535 | 20945.96042901 |
| 20261112-v9-model-only | 9 | laya_original_off_model_only_low | laya_original_on_model_only_low | 39 | 89 | 15 | 16 | 14 | 0.09454854 | 0.0681617 | 2169.24428752 | 4015.83057132 |
| 20261112-v9-model-only | 10 | laya_trained_off_model_only_low | laya_trained_on_model_only_low | 39 | 89 | 11 | 14 | 13 | 0.05695601 | 0.04980155 | 3286.89166366 | 1416.0899849 |
| 20261112-v9-model-only | 11 | kev_original_off_model_only_low | kev_original_on_model_only_low | 51 | 89 | 15 | 18 | 19 | 0.07003935 | 0.06494806 | 12460.06695996 | 9065.16134146 |
| 20261112-v9-model-only | 12 | kev_trained_off_model_only_low | kev_trained_on_model_only_low | 84 | 89 | 60 | 57 | 16 | 1.054466 | 0.9167199 | 19694.76496656 | 19603.11774734 |
| 20261112-v9-model-only | 13 | laya_original_off_model_only_max | laya_original_on_model_only_max | 42 | 89 | 24 | 19 | 5 | 0.08708049 | 0.13727857 | 4869.96122989 | 4535.04054982 |
| 20261112-v9-model-only | 14 | laya_trained_off_model_only_max | laya_trained_on_model_only_max | 38 | 89 | 24 | 20 | 6 | 0.07046604 | 0.08377243 | 3055.11896284 | 4258.9345522 |
| 20261112-v9-model-only | 15 | kev_original_off_model_only_max | kev_original_on_model_only_max | 39 | 89 | 24 | 25 | 16 | 0.1967238 | 0.14892206 | 8428.5133245 | 6979.96702765 |
| 20261112-v9-model-only | 16 | kev_trained_off_model_only_max | kev_trained_on_model_only_max | 66 | 89 | 46 | 48 | 10 | 1.4434448 | 1.44001722 | 26795.75995911 | 27494.51751012 |
| 20261112-v9-joint-paired | 1 | laya_original_off | laya_original_on | 9 | 89 | 6 | 6 | 4 | 0.066371 | 0.05675845 | 815.73554033 | 776.40322024 |
| 20261112-v9-joint-paired | 2 | laya_trained_off | laya_trained_on | 13 | 89 | 9 | 10 | 4 | 0.03983676 | 0.03845006 | 198.49131844 | 666.43680301 |
| 20261112-v9-joint-paired | 3 | kev_original_off | kev_original_on | 31 | 89 | 16 | 14 | 11 | 0.0556254 | 0.06082787 | 4630.52734831 | 4689.57486274 |
| 20261112-v9-joint-paired | 4 | kev_trained_off | kev_trained_on | 74 | 89 | 55 | 50 | 16 | 0.77648032 | 0.67823773 | 12180.47340016 | 12175.90761211 |
| 20261108-v9-rq1-glm | 1 | laya_original_off | laya_original_on | 15 | 89 | 8 | 9 | 4 | 0.08898859 | 0.11227356 | 628.41382699 | 501.23189345 |
| 20261108-v9-rq1-glm | 2 | laya_trained_off | laya_trained_on | 22 | 89 | 13 | 11 | 5 | 0.09012806 | 0.13704358 | 544.82078982 | 681.2293672 |
| 20261108-v9-rq1-glm | 3 | kev_original_off | kev_original_on | 54 | 89 | 14 | 20 | 26 | 0.10219006 | 0.10615056 | 8886.29598572 | 11171.57097 |
| 20261108-v9-rq1-glm | 4 | kev_trained_off | kev_trained_on | 30 | 89 | 24 | 23 | 10 | 0.8518578 | 1.28046038 | 9398.89423005 | 8862.81386122 |
| 20261111-v9-joint-followup | 1 | laya_original_off | laya_original_on | 2 | 2 | 2 | 2 | 2 | 0.0360518 | 0.033378 | 51.86429883 | 27.87098366 |
| 20261111-v9-joint-followup | 2 | laya_trained_off | laya_trained_on | 2 | 2 | 2 | 2 | 1 | 0.01114295 | 0.0168728 | 30.13788751 | 93.31192777 |
| 20261111-v9-joint-followup | 3 | kev_original_off | kev_original_on | 2 | 2 | 1 | 1 | 1 | 0.00152466 | 0.0017495 | 197.32804872 | 122.05339282 |
| 20261111-v9-joint-followup | 4 | kev_trained_off | kev_trained_on | 2 | 2 | 2 | 2 | 2 | 0.0294412 | 0.0318371 | 184.58347157 | 139.74823989 |
| 20261210-v9-rq4-teacher-summary | 1 | laya_trained_off | laya_trained_on | 2 | 2 | 2 | 2 | 0 |  |  | 83.93022485 | 23.14918362 |
| 20261210-v9-rq4-teacher-summary | 2 | kev_trained_off | kev_trained_on | 2 | 2 | 2 | 2 | 2 | 0.0535598 | 0.018298 | 137.45826312 | 90.18826461 |

## 固定模型的动态 Effort-only

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261207-v9-rq4-effort-only | 1 | laya_trained_off | laya_effort_only_luna | 2 | 2 | 2 | 2 | 1 | 0.03054435 | 0.0033742 | 25.48611276 | 17.3999211 |
| 20261207-v9-rq4-effort-only | 2 | kev_trained_off | kev_effort_only_luna | 0 | 2 | 0 | 0 | 0 |  |  |  |  |
| 20261207-v9-rq4-effort-only-kev-cpu | 1 | kev_trained_off | kev_effort_only_luna | 0 | 2 | 0 | 0 | 0 |  |  |  |  |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | 1 | kev_trained_off | kev_effort_only_luna | 2 | 2 | 2 | 2 | 2 | 0.0455176 | 0.01107338 | 1477.89097233 | 1172.54047683 |

## 联合动作与 Model→Effort

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261210-v9-rq2-rq4-followup | 4 | laya_trained_off | laya_model_then_effort | 2 | 2 | 2 | 1 | 1 | 0.01758913 | 0.0046958 | 83.93022485 | 11.81549434 |
| 20261210-v9-rq2-rq4-followup | 11 | kev_trained_off | kev_model_then_effort | 2 | 2 | 2 | 2 | 2 | 0.0535598 | 0.0372544 | 137.45826312 | 148.27845794 |

## 确定性摘要与教师短评

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261210-v9-rq4-teacher-summary | 4 | laya_trained_off | laya_extractive_summary | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.00310542 | 83.93022485 | 20.34137314 |
| 20261210-v9-rq4-teacher-summary | 5 | laya_extractive_summary | laya_trained_on | 2 | 2 | 2 | 2 | 0 |  |  | 20.34137314 | 23.14918362 |
| 20261210-v9-rq4-teacher-summary | 7 | kev_trained_off | kev_extractive_summary | 2 | 2 | 2 | 2 | 2 | 0.0535598 | 0.0248826 | 137.45826312 | 79.43458478 |
| 20261210-v9-rq4-teacher-summary | 8 | kev_extractive_summary | kev_trained_on | 2 | 2 | 2 | 2 | 2 | 0.0248826 | 0.018298 | 79.43458478 | 90.18826461 |

## 联合动作与 Model-only

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 33 | laya_original_off | laya_original_off_model_only_low | 8 | 89 | 6 | 4 | 4 | 0.08012812 | 0.00879212 | 158.49722615 | 147.39275025 |
| 20261112-v9-model-only | 34 | laya_original_off | laya_original_off_model_only_high | 8 | 89 | 5 | 5 | 3 | 0.064173 | 0.00597012 | 163.84443061 | 136.52770086 |
| 20261112-v9-model-only | 35 | laya_original_off | laya_original_off_model_only_max | 9 | 89 | 7 | 7 | 1 | 0.02697344 | 0.01794657 | 172.16680694 | 759.28165384 |
| 20261112-v9-model-only | 36 | laya_original_on | laya_original_on_model_only_low | 8 | 89 | 4 | 3 | 4 | 0.0569872 | 0.0242948 | 101.20662867 | 246.0089935 |
| 20261112-v9-model-only | 37 | laya_original_on | laya_original_on_model_only_high | 9 | 89 | 4 | 2 | 4 | 0.0569872 | 0.01642984 | 111.81223099 | 372.3811402 |
| 20261112-v9-model-only | 38 | laya_original_on | laya_original_on_model_only_max | 8 | 89 | 4 | 3 | 2 | 0.02137165 | 0.04565129 | 106.64861451 | 186.2830728 |
| 20261112-v9-model-only | 39 | laya_trained_off | laya_trained_off_model_only_low | 9 | 89 | 5 | 3 | 3 | 0.02535785 | 0.01546241 | 162.61164959 | 110.94675611 |
| 20261112-v9-model-only | 40 | laya_trained_off | laya_trained_off_model_only_high | 11 | 89 | 7 | 8 | 2 | 0.02294415 | 0.00814146 | 200.70459739 | 149.63807775 |
| 20261112-v9-model-only | 41 | laya_trained_off | laya_trained_off_model_only_max | 14 | 89 | 9 | 9 | 0 |  |  | 258.07611586 | 1468.45117523 |
| 20261112-v9-model-only | 42 | laya_trained_on | laya_trained_on_model_only_low | 10 | 89 | 7 | 5 | 1 | 0.00779292 | 0.00143242 | 632.01324227 | 74.84217874 |
| 20261112-v9-model-only | 43 | laya_trained_on | laya_trained_on_model_only_high | 8 | 89 | 6 | 4 | 1 | 0.00779292 | 0.00259735 | 548.54382907 | 120.38474802 |
| 20261112-v9-model-only | 44 | laya_trained_on | laya_trained_on_model_only_max | 8 | 89 | 6 | 4 | 0 |  |  | 543.87626002 | 1245.48676669 |
| 20261112-v9-model-only | 45 | kev_original_off | kev_original_off_model_only_low | 31 | 89 | 17 | 9 | 17 | 0.09329511 | 0.06284519 | 3506.82682893 | 8913.06996291 |
| 20261112-v9-model-only | 46 | kev_original_off | kev_original_off_model_only_high | 31 | 89 | 17 | 16 | 15 | 0.08127899 | 0.08385786 | 3506.82682893 | 10002.58030882 |
| 20261112-v9-model-only | 47 | kev_original_off | kev_original_off_model_only_max | 28 | 89 | 17 | 17 | 12 | 0.06797543 | 0.13408764 | 3232.75537267 | 6433.47677759 |
| 20261112-v9-model-only | 48 | kev_original_on | kev_original_on_model_only_low | 30 | 89 | 15 | 12 | 5 | 0.01823818 | 0.01475376 | 4721.09933103 | 3047.44176747 |
| 20261112-v9-model-only | 49 | kev_original_on | kev_original_on_model_only_high | 30 | 89 | 14 | 17 | 6 | 0.02812776 | 0.02967738 | 4777.38039173 | 4180.37414852 |
| 20261112-v9-model-only | 50 | kev_original_on | kev_original_on_model_only_max | 30 | 89 | 14 | 18 | 7 | 0.02938436 | 0.0484475 | 4842.57185861 | 4421.28288877 |
| 20261112-v9-model-only | 51 | kev_trained_off | kev_trained_off_model_only_low | 75 | 89 | 54 | 54 | 37 | 2.2039006 | 2.5278894 | 12776.7832283 | 17051.75865862 |
| 20261112-v9-model-only | 52 | kev_trained_off | kev_trained_off_model_only_high | 73 | 89 | 54 | 52 | 32 | 1.95579145 | 2.9799725 | 12254.1354181 | 17314.46112667 |
| 20261112-v9-model-only | 53 | kev_trained_off | kev_trained_off_model_only_max | 64 | 89 | 50 | 43 | 19 | 1.16669792 | 3.8553245 | 11060.83422769 | 27859.34580092 |
| 20261112-v9-model-only | 54 | kev_trained_on | kev_trained_on_model_only_low | 74 | 89 | 47 | 52 | 4 | 0.19970436 | 0.2153729 | 12914.20897683 | 16875.13639985 |
| 20261112-v9-model-only | 55 | kev_trained_on | kev_trained_on_model_only_high | 68 | 89 | 43 | 52 | 7 | 0.32928409 | 0.2673698 | 11522.10681302 | 22403.42565502 |
| 20261112-v9-model-only | 56 | kev_trained_on | kev_trained_on_model_only_max | 60 | 89 | 41 | 43 | 4 | 0.1249716 | 0.6262311 | 10209.34984912 | 26398.81617783 |
| 20261112-v9-joint-paired | 17 | laya_trained_off | laya_trained_off_model_only_max | 15 | 89 | 10 | 10 | 0 |  |  | 272.20496398 | 1476.82449618 |
| 20261112-v9-joint-paired | 18 | laya_trained_on | laya_trained_on_model_only_low | 11 | 89 | 8 | 6 | 1 | 0.00779292 | 0.00143242 | 641.93407055 | 82.14662564 |
| 20261112-v9-joint-paired | 19 | laya_trained_on | laya_trained_on_model_only_high | 9 | 89 | 7 | 5 | 1 | 0.00779292 | 0.00259735 | 558.46465735 | 136.91698954 |
| 20261112-v9-joint-paired | 20 | laya_trained_on | laya_trained_on_model_only_max | 9 | 89 | 7 | 4 | 0 |  |  | 553.79708829 | 1251.75153899 |
| 20261112-v9-joint-paired | 21 | kev_original_off | kev_original_off_model_only_low | 32 | 89 | 17 | 10 | 17 | 0.09329511 | 0.06284519 | 3612.16143064 | 9884.1669588 |
| 20261112-v9-joint-paired | 25 | kev_original_on | kev_original_on_model_only_high | 31 | 89 | 14 | 18 | 6 | 0.02812776 | 0.02967738 | 4843.57445645 | 4812.98150403 |
| 20261112-v9-joint-paired | 26 | kev_original_on | kev_original_on_model_only_max | 31 | 89 | 14 | 18 | 7 | 0.02938436 | 0.0484475 | 4908.76592333 | 5053.24363127 |
| 20261112-v9-joint-paired | 27 | kev_trained_off | kev_trained_off_model_only_low | 76 | 89 | 54 | 55 | 37 | 2.2039006 | 2.5278894 | 12856.21985594 | 17106.51121896 |
| 20261112-v9-joint-paired | 28 | kev_trained_off | kev_trained_off_model_only_high | 74 | 89 | 54 | 53 | 32 | 1.95579145 | 2.9799725 | 12333.57204573 | 17380.78388995 |
| 20261112-v9-joint-paired | 29 | kev_trained_off | kev_trained_off_model_only_max | 65 | 89 | 50 | 44 | 19 | 1.16669792 | 3.8553245 | 11140.27085533 | 28018.88840535 |
| 20261112-v9-joint-paired | 30 | kev_trained_on | kev_trained_on_model_only_low | 75 | 89 | 48 | 53 | 4 | 0.19970436 | 0.2153729 | 12991.23115563 | 16940.67942009 |
| 20261112-v9-joint-paired | 31 | kev_trained_on | kev_trained_on_model_only_high | 69 | 89 | 44 | 53 | 7 | 0.32928409 | 0.2673698 | 11599.12899182 | 22492.96171463 |
| 20261112-v9-joint-paired | 32 | kev_trained_on | kev_trained_on_model_only_max | 61 | 89 | 42 | 44 | 4 | 0.1249716 | 0.6262311 | 10286.37202792 | 26603.62760636 |

## 尚无结果

- kev_supervision_S2_S3 与完整S组尚缺 2 个有效任务对
- 供应商实收及 Router/工具/计算资源 USD

## 运行

`PYTHONPATH=our-project/code/src python3 -m modelrouter.benchmark.research_results --root . --task-metadata our-project/results/benchmarks/rq5_task_metadata.json`

source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。

S组固定各架构父权重与seed42；requested字段仅为计划，实际更新及记录数取原训练日志或native_metrics，缺失保留为空。两模型完整组复用20261111-v9-rq4-joint权重，复用记录与新增训练、历史失败分列；kev_supervision_full在当前批的两题官方评测沿原记录统计。独立联合验证为0；官方任务评分另列，不计作训练验证。
