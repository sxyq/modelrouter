# RQ4 真实公开结果

reward 沿正式 CSV：有效 0/1 与缺分分列；official_reward 保留原官方分数。
请求、选择、费用及路由耗时包含原 CSV 累计的全部尝试；不新增 Trial。
对照只使用双方同题同 seed 有效且档位比较可用的位置；费用另取双方费用齐全子集。
各批及对照保留各自任务、权重和协议；跨表重复位置不可相加。
旧 SYNTHETIC 数值由真实汇总替换；空字段保留为空。

## 来源

| run_id | positions | valid_reward_1 | valid_reward_0 | missing_reward | per_episode_mtime |
| --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 2136 | 737 | 594 | 805 | 2026-12-05T08:32:45.724553+08:00 |
| 20261112-v9-joint-paired | 957 | 295 | 206 | 456 | 2026-12-05T04:45:34+08:00 |
| 20261108-v9-rq1-glm | 1513 | 504 | 539 | 470 | 2026-12-02T02:54:58+08:00 |
| 20261111-v9-joint-followup | 54 | 46 | 5 | 3 | 2026-12-05T08:32:45.649071+08:00 |

## 输入

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261111-v9-joint-followup | 11 | laya_trained_on | laya_trained_without_T | 2 | 2 | 2 | 2 | 2 | 0.02466572 | 0.0287939 | 93.31192777 | 12.91740042 |
| 20261111-v9-joint-followup | 12 | laya_trained_on | laya_trained_without_M | 2 | 2 | 2 | 2 | 2 | 0.02466572 | 0.0292593 | 93.31192777 | 12.65677557 |
| 20261111-v9-joint-followup | 13 | laya_trained_on | laya_trained_without_H | 2 | 2 | 2 | 2 | 1 | 0.0168728 | 0.02182617 | 93.31192777 | 42.67479122 |
| 20261111-v9-joint-followup | 16 | kev_trained_on | kev_trained_without_T | 2 | 2 | 2 | 2 | 2 | 0.0318371 | 0.0258835 | 139.74823989 | 125.7577437 |
| 20261111-v9-joint-followup | 17 | kev_trained_on | kev_trained_without_M | 1 | 2 | 1 | 1 | 1 | 0.0217897 | 0.00568519 | 89.5975646 | 110.88182323 |
| 20261111-v9-joint-followup | 18 | kev_trained_on | kev_trained_without_H | 2 | 2 | 2 | 2 | 2 | 0.0318371 | 0.0265662 | 139.74823989 | 122.94066327 |

## 训练版本

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 17 | laya_original_off | laya_trained_off | 10 | 89 | 6 | 7 | 6 | 0.2087087 | 0.41563877 | 827.26496772 | 180.7111002 |
| 20261112-v9-model-only | 18 | laya_original_on | laya_trained_on | 8 | 89 | 3 | 6 | 3 | 0.035576 | 0.02686372 | 723.76150284 | 151.02896794 |
| 20261112-v9-model-only | 19 | kev_original_off | kev_trained_off | 33 | 89 | 17 | 24 | 29 | 0.16901328 | 1.45753554 | 4820.63714402 | 5446.13259252 |
| 20261112-v9-model-only | 20 | kev_original_on | kev_trained_on | 33 | 89 | 15 | 25 | 6 | 0.03270502 | 0.27562508 | 6416.70183021 | 5000.13579347 |
| 20261112-v9-model-only | 21 | laya_original_off_model_only_high | laya_trained_off_model_only_high | 39 | 89 | 25 | 22 | 12 | 0.12355054 | 0.15023028 | 1256.29254626 | 743.8276658 |
| 20261112-v9-model-only | 22 | laya_original_on_model_only_high | laya_trained_on_model_only_high | 36 | 89 | 20 | 17 | 9 | 0.0559834 | 0.05650303 | 1811.90398999 | 543.98807636 |
| 20261112-v9-model-only | 23 | kev_original_off_model_only_high | kev_trained_off_model_only_high | 52 | 89 | 26 | 39 | 18 | 0.15584306 | 1.2632152 | 9422.06008826 | 11983.87516175 |
| 20261112-v9-model-only | 24 | kev_original_on_model_only_high | kev_trained_on_model_only_high | 51 | 89 | 28 | 38 | 8 | 0.0570122 | 0.3280408 | 9234.5770488 | 13505.31540341 |
| 20261112-v9-model-only | 25 | laya_original_off_model_only_low | laya_trained_off_model_only_low | 39 | 89 | 15 | 12 | 14 | 0.0681493 | 0.05659337 | 2168.41964949 | 4079.25051974 |
| 20261112-v9-model-only | 26 | laya_original_on_model_only_low | laya_trained_on_model_only_low | 38 | 89 | 16 | 16 | 10 | 0.04734888 | 0.03517038 | 3952.18192664 | 1415.6623554 |
| 20261112-v9-model-only | 27 | kev_original_off_model_only_low | kev_trained_off_model_only_low | 54 | 89 | 13 | 39 | 20 | 0.11252502 | 1.3981686 | 13323.66533956 | 10436.37556087 |
| 20261112-v9-model-only | 28 | kev_original_on_model_only_low | kev_trained_on_model_only_low | 52 | 89 | 14 | 37 | 10 | 0.03066678 | 0.5348308 | 9664.3021001 | 11377.79295066 |
| 20261112-v9-model-only | 29 | laya_original_off_model_only_max | laya_trained_off_model_only_max | 39 | 89 | 23 | 24 | 5 | 0.11812642 | 0.07792263 | 4276.7880124 | 2485.86955993 |
| 20261112-v9-model-only | 30 | laya_original_on_model_only_max | laya_trained_on_model_only_max | 36 | 89 | 18 | 19 | 6 | 0.15511911 | 0.12221184 | 5105.52337549 | 4222.43469756 |
| 20261112-v9-model-only | 31 | kev_original_off_model_only_max | kev_trained_off_model_only_max | 37 | 89 | 23 | 22 | 10 | 0.13292634 | 1.9096446 | 8042.89794312 | 12832.21332726 |
| 20261112-v9-model-only | 32 | kev_original_on_model_only_max | kev_trained_on_model_only_max | 45 | 89 | 28 | 33 | 10 | 0.0827347 | 1.44001722 | 10210.79616033 | 13164.56532277 |
| 20261112-v9-joint-paired | 5 | laya_original_off | laya_trained_off | 9 | 89 | 5 | 6 | 6 | 0.2087087 | 0.41563877 | 801.9375552 | 159.16371963 |
| 20261112-v9-joint-paired | 7 | kev_original_off | kev_trained_off | 32 | 89 | 17 | 23 | 29 | 0.16901328 | 1.45753554 | 4728.59221085 | 5353.13902821 |
| 20261108-v9-rq1-glm | 5 | laya_original_off | laya_trained_off | 18 | 89 | 12 | 11 | 6 | 0.07787562 | 0.09658031 | 1846.15524747 | 449.34343709 |
| 20261108-v9-rq1-glm | 6 | laya_original_on | laya_trained_on | 15 | 89 | 9 | 7 | 4 | 0.07499469 | 0.12199358 | 504.37287334 | 521.91382418 |
| 20261108-v9-rq1-glm | 7 | kev_original_off | kev_trained_off | 29 | 89 | 8 | 23 | 15 | 0.05303638 | 2.2504176 | 4173.95882888 | 9439.35380687 |
| 20261108-v9-rq1-glm | 8 | kev_original_on | kev_trained_on | 34 | 89 | 16 | 26 | 16 | 0.06056846 | 2.02804576 | 7138.06382483 | 9068.24594064 |
| 20261111-v9-joint-followup | 5 | laya_original_off | laya_trained_off | 2 | 2 | 2 | 2 | 1 | 0.02697344 | 0.01114295 | 51.86429883 | 30.13788751 |
| 20261111-v9-joint-followup | 6 | laya_original_on | laya_trained_on | 2 | 2 | 2 | 2 | 2 | 0.033378 | 0.02466572 | 27.87098366 | 93.31192777 |
| 20261111-v9-joint-followup | 7 | kev_original_off | kev_trained_off | 2 | 2 | 1 | 2 | 1 | 0.00152466 | 0.0154708 | 197.32804872 | 184.58347157 |
| 20261111-v9-joint-followup | 8 | kev_original_on | kev_trained_on | 2 | 2 | 1 | 2 | 2 | 0.0030061 | 0.0318371 | 122.05339282 | 139.74823989 |

## 教师

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 1 | laya_original_off | laya_original_on | 6 | 89 | 3 | 3 | 4 | 0.066371 | 0.05675845 | 719.1953688 | 711.08704461 |
| 20261112-v9-model-only | 2 | laya_trained_off | laya_trained_on | 11 | 89 | 7 | 8 | 4 | 0.03983676 | 0.03845006 | 160.30666557 | 640.07728814 |
| 20261112-v9-model-only | 3 | kev_original_off | kev_original_on | 29 | 89 | 15 | 13 | 11 | 0.0556254 | 0.06082787 | 4427.82329368 | 4540.23664238 |
| 20261112-v9-model-only | 4 | kev_trained_off | kev_trained_on | 72 | 89 | 54 | 49 | 16 | 0.77648032 | 0.67823773 | 11780.94586983 | 11926.14549475 |
| 20261112-v9-model-only | 5 | laya_original_off_model_only_high | laya_original_on_model_only_high | 38 | 89 | 24 | 20 | 14 | 0.17783724 | 0.0968622 | 1275.95135912 | 646.07591392 |
| 20261112-v9-model-only | 6 | laya_trained_off_model_only_high | laya_trained_on_model_only_high | 37 | 89 | 22 | 19 | 9 | 0.05737206 | 0.02962023 | 1849.59643645 | 556.62008791 |
| 20261112-v9-model-only | 7 | kev_original_off_model_only_high | kev_original_on_model_only_high | 49 | 89 | 26 | 27 | 16 | 0.10207932 | 0.17348474 | 13054.87030224 | 12877.07056362 |
| 20261112-v9-model-only | 8 | kev_trained_off_model_only_high | kev_trained_on_model_only_high | 74 | 89 | 54 | 55 | 19 | 1.2019421 | 0.9085329 | 18365.72808535 | 20945.96042901 |
| 20261112-v9-model-only | 9 | laya_original_off_model_only_low | laya_original_on_model_only_low | 39 | 89 | 15 | 16 | 14 | 0.09454854 | 0.0681617 | 2169.24428752 | 4015.83057132 |
| 20261112-v9-model-only | 10 | laya_trained_off_model_only_low | laya_trained_on_model_only_low | 39 | 89 | 11 | 14 | 13 | 0.05695601 | 0.04980155 | 3286.89166366 | 1416.0899849 |
| 20261112-v9-model-only | 11 | kev_original_off_model_only_low | kev_original_on_model_only_low | 48 | 89 | 13 | 15 | 19 | 0.07003935 | 0.06494806 | 12215.26427062 | 8677.12835237 |
| 20261112-v9-model-only | 12 | kev_trained_off_model_only_low | kev_trained_on_model_only_low | 82 | 89 | 58 | 56 | 16 | 1.054466 | 0.9167199 | 19611.68526097 | 19303.28484295 |
| 20261112-v9-model-only | 13 | laya_original_off_model_only_max | laya_original_on_model_only_max | 41 | 89 | 23 | 18 | 5 | 0.08708049 | 0.13727857 | 4202.27819875 | 4515.80463268 |
| 20261112-v9-model-only | 14 | laya_trained_off_model_only_max | laya_trained_on_model_only_max | 38 | 89 | 24 | 20 | 6 | 0.07046604 | 0.08377243 | 3055.11896284 | 4258.9345522 |
| 20261112-v9-model-only | 15 | kev_original_off_model_only_max | kev_original_on_model_only_max | 38 | 89 | 23 | 24 | 16 | 0.1967238 | 0.14892206 | 8340.54904782 | 6865.66429975 |
| 20261112-v9-model-only | 16 | kev_trained_off_model_only_max | kev_trained_on_model_only_max | 66 | 89 | 46 | 48 | 10 | 1.4434448 | 1.44001722 | 26795.75995911 | 27494.51751012 |
| 20261112-v9-joint-paired | 2 | laya_trained_off | laya_trained_on | 10 | 89 | 6 | 7 | 4 | 0.03983676 | 0.03845006 | 138.75928501 | 555.88062368 |
| 20261112-v9-joint-paired | 3 | kev_original_off | kev_original_on | 28 | 89 | 15 | 13 | 11 | 0.0556254 | 0.06082787 | 4335.7783605 | 4470.70347071 |
| 20261108-v9-rq1-glm | 1 | laya_original_off | laya_original_on | 14 | 89 | 8 | 9 | 4 | 0.08898859 | 0.11227356 | 605.2105289 | 487.28715078 |
| 20261108-v9-rq1-glm | 2 | laya_trained_off | laya_trained_on | 21 | 89 | 13 | 11 | 5 | 0.09012806 | 0.13704358 | 533.51742791 | 671.6308259 |
| 20261108-v9-rq1-glm | 3 | kev_original_off | kev_original_on | 53 | 89 | 14 | 19 | 26 | 0.10219006 | 0.10615056 | 8749.21031034 | 10695.44629268 |
| 20261108-v9-rq1-glm | 4 | kev_trained_off | kev_trained_on | 28 | 89 | 23 | 21 | 10 | 0.8518578 | 1.28046038 | 9071.17203223 | 8549.01694353 |
| 20261111-v9-joint-followup | 1 | laya_original_off | laya_original_on | 2 | 2 | 2 | 2 | 2 | 0.0360518 | 0.033378 | 51.86429883 | 27.87098366 |
| 20261111-v9-joint-followup | 2 | laya_trained_off | laya_trained_on | 2 | 2 | 2 | 2 | 1 | 0.01114295 | 0.0168728 | 30.13788751 | 93.31192777 |
| 20261111-v9-joint-followup | 3 | kev_original_off | kev_original_on | 2 | 2 | 1 | 1 | 1 | 0.00152466 | 0.0017495 | 197.32804872 | 122.05339282 |
| 20261111-v9-joint-followup | 4 | kev_trained_off | kev_trained_on | 2 | 2 | 2 | 2 | 2 | 0.0294412 | 0.0318371 | 184.58347157 | 139.74823989 |

## 联合动作与 Model-only

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 33 | laya_original_off | laya_original_off_model_only_low | 6 | 89 | 4 | 3 | 4 | 0.08012812 | 0.00879212 | 102.72650921 | 103.52343172 |
| 20261112-v9-model-only | 34 | laya_original_off | laya_original_off_model_only_high | 8 | 89 | 5 | 5 | 3 | 0.064173 | 0.00597012 | 163.84443061 | 136.52770086 |
| 20261112-v9-model-only | 35 | laya_original_off | laya_original_off_model_only_max | 8 | 89 | 6 | 6 | 1 | 0.02697344 | 0.01794657 | 146.83939442 | 91.5986227 |
| 20261112-v9-model-only | 36 | laya_original_on | laya_original_on_model_only_low | 6 | 89 | 3 | 3 | 4 | 0.0569872 | 0.0242948 | 56.40879591 | 54.71012614 |
| 20261112-v9-model-only | 37 | laya_original_on | laya_original_on_model_only_high | 7 | 89 | 3 | 2 | 4 | 0.0569872 | 0.01642984 | 67.01439823 | 61.61773306 |
| 20261112-v9-model-only | 38 | laya_original_on | laya_original_on_model_only_max | 6 | 89 | 3 | 2 | 2 | 0.02137165 | 0.04565129 | 56.40879591 | 153.01891172 |
| 20261112-v9-model-only | 39 | laya_trained_off | laya_trained_off_model_only_low | 7 | 89 | 4 | 3 | 3 | 0.02535785 | 0.01546241 | 100.80685586 | 68.78364342 |
| 20261112-v9-model-only | 40 | laya_trained_off | laya_trained_off_model_only_high | 8 | 89 | 5 | 5 | 2 | 0.02294415 | 0.00814146 | 117.38933149 | 75.76496841 |
| 20261112-v9-model-only | 41 | laya_trained_off | laya_trained_off_model_only_max | 12 | 89 | 8 | 8 | 0 |  |  | 196.27132213 | 1425.48411897 |
| 20261112-v9-model-only | 42 | laya_trained_on | laya_trained_on_model_only_low | 9 | 89 | 6 | 5 | 1 | 0.00779292 | 0.00143242 | 615.57455568 | 64.77033167 |
| 20261112-v9-model-only | 43 | laya_trained_on | laya_trained_on_model_only_high | 7 | 89 | 5 | 4 | 1 | 0.00779292 | 0.00259735 | 532.10514248 | 65.59771513 |
| 20261112-v9-model-only | 44 | laya_trained_on | laya_trained_on_model_only_max | 8 | 89 | 6 | 4 | 0 |  |  | 543.87626002 | 1245.48676669 |
| 20261112-v9-model-only | 45 | kev_original_off | kev_original_off_model_only_low | 29 | 89 | 15 | 8 | 17 | 0.09329511 | 0.06284519 | 3103.29099304 | 8669.16725596 |
| 20261112-v9-model-only | 46 | kev_original_off | kev_original_off_model_only_high | 28 | 89 | 14 | 14 | 15 | 0.08127899 | 0.08385786 | 2996.75534085 | 9373.52540043 |
| 20261112-v9-model-only | 47 | kev_original_off | kev_original_off_model_only_max | 26 | 89 | 15 | 16 | 12 | 0.06797543 | 0.13408764 | 2829.21953678 | 6008.83265984 |
| 20261112-v9-model-only | 48 | kev_original_on | kev_original_on_model_only_low | 29 | 89 | 14 | 11 | 5 | 0.01823818 | 0.01475376 | 4637.95517538 | 2836.05707028 |
| 20261112-v9-model-only | 49 | kev_original_on | kev_original_on_model_only_high | 29 | 89 | 13 | 16 | 6 | 0.02812776 | 0.02967738 | 4694.23623608 | 4113.4794904 |
| 20261112-v9-model-only | 50 | kev_original_on | kev_original_on_model_only_max | 29 | 89 | 13 | 18 | 7 | 0.02938436 | 0.0484475 | 4759.42770297 | 4367.17869437 |
| 20261112-v9-model-only | 51 | kev_trained_off | kev_trained_off_model_only_low | 74 | 89 | 53 | 53 | 37 | 2.2039006 | 2.5278894 | 12456.69232561 | 16722.90519203 |
| 20261112-v9-model-only | 52 | kev_trained_off | kev_trained_off_model_only_high | 72 | 89 | 53 | 51 | 32 | 1.95579145 | 2.9799725 | 11934.0445154 | 16876.10130509 |
| 20261112-v9-model-only | 53 | kev_trained_off | kev_trained_off_model_only_max | 61 | 89 | 48 | 41 | 19 | 1.16669792 | 3.8553245 | 10542.91264097 | 27036.21053327 |
| 20261112-v9-model-only | 54 | kev_trained_on | kev_trained_on_model_only_low | 71 | 89 | 46 | 50 | 4 | 0.19970436 | 0.2153729 | 12399.60659361 | 16181.82039869 |
| 20261112-v9-model-only | 55 | kev_trained_on | kev_trained_on_model_only_high | 67 | 89 | 43 | 51 | 7 | 0.32928409 | 0.2673698 | 11349.36687446 | 21999.32411714 |
| 20261112-v9-model-only | 56 | kev_trained_on | kev_trained_on_model_only_max | 59 | 89 | 41 | 43 | 4 | 0.1249716 | 0.6262311 | 10036.60991056 | 26082.91974522 |
| 20261112-v9-joint-paired | 15 | laya_trained_off | laya_trained_off_model_only_low | 6 | 89 | 3 | 2 | 3 | 0.02535785 | 0.01546241 | 79.2594753 | 62.54562766 |
| 20261112-v9-joint-paired | 16 | laya_trained_off | laya_trained_off_model_only_high | 7 | 89 | 4 | 4 | 2 | 0.02294415 | 0.00814146 | 95.84195093 | 59.10619045 |
| 20261112-v9-joint-paired | 17 | laya_trained_off | laya_trained_off_model_only_max | 11 | 89 | 7 | 7 | 0 |  |  | 174.72394156 | 1401.91041325 |
| 20261112-v9-joint-paired | 21 | kev_original_off | kev_original_off_model_only_low | 27 | 89 | 14 | 7 | 16 | 0.09177045 | 0.06133928 | 2905.96294432 | 6518.4551679 |
| 20261112-v9-joint-paired | 22 | kev_original_off | kev_original_off_model_only_high | 27 | 89 | 14 | 13 | 15 | 0.08127899 | 0.08385786 | 2904.71040768 | 9281.23626698 |
| 20261112-v9-joint-paired | 23 | kev_original_off | kev_original_off_model_only_max | 25 | 89 | 15 | 15 | 12 | 0.06797543 | 0.13408764 | 2737.17460361 | 5920.18472592 |
| 20261112-v9-joint-paired | 31 | kev_trained_on | kev_trained_on_model_only_high | 66 | 89 | 43 | 50 | 7 | 0.32928409 | 0.2673698 | 11150.93396188 | 18542.19506199 |

## 尚无结果

- 固定模型的动态 Effort-only 和 Model→Effort 分层动作对照
- T-only、M-only、H-only 的任务级成对结果
- 相同父权重和预算下，S1/S2/S3 独立及组合训练监督的任务级结果
- 确定性摘要与独立教师短评的成对结果
- 供应商实收及 Router/工具/计算资源 USD

## 运行

`python3 our-project/code/src/modelrouter/benchmark/research_results.py --root /Users/sunyiyang/Desktop/Project/路由`

source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。
