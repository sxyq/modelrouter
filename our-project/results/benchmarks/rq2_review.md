# RQ2 真实公开结果

reward 沿正式 CSV：有效 0/1 与缺分分列；official_reward 保留原官方分数。
请求、选择、费用及路由耗时包含原 CSV 累计的全部尝试；不新增 Trial。
对照只使用双方同题同 seed 有效且档位比较可用的位置；费用另取双方费用齐全子集。
各批及对照保留各自任务、权重和协议；跨表重复位置不可相加。
旧 SYNTHETIC 数值由真实汇总替换；空字段保留为空。

## 来源

| run_id | positions | ended | running | not_started | unavailable | valid_reward_1 | valid_reward_0 | missing_reward | per_episode_mtime |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 2136 | 2136 | 0 | 0 | 0 | 753 | 602 | 781 | 2026-12-11T13:06:45+08:00 |
| 20261112-v9-joint-paired | 957 | 957 | 0 | 0 | 0 | 306 | 210 | 441 | 2026-12-11T12:41:30+08:00 |
| 20261108-v9-rq1-glm | 1513 | 1513 | 0 | 0 | 0 | 512 | 545 | 456 | 2026-12-11T04:07:05+08:00 |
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

## 费用与路由计量（已报告部分）

| run_id | generator_known_reference_usd_known_sum | teacher_known_reference_usd_known_sum | unknown_provider_cost_requests_known_sum | reference_complete_positions | router_wall_s_known_sum | router_wall_s_reported_positions | complete_cost_usd |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 87.27435878 | 0.68958452 | 4243 | 490 | 436486.31235338 | 2136 |  |
| 20261112-v9-joint-paired | 30.56856138 | 0.10946608 | 1530 | 266 | 77818.90479713 | 957 |  |
| 20261108-v9-rq1-glm | 78.28774171 | 0.18308422 | 2444 | 551 | 110235.14932624 | 1513 |  |
| 20261111-v9-joint-followup | 0.83143993 | 0.00845 | 13 | 42 | 1813.40404779 | 54 |  |
| 20261206-v9-rq3-subtask | 0.18319903 |  | 14 | 3 | 3448.68088771 | 8 |  |
| 20261206-v9-rq3-subtask-kev-cpu | 0.13197611 |  | 7 | 2 | 1642.6510757 | 8 |  |
| 20261207-v9-rq4-effort-only | 0.15476079 |  | 3 | 7 | 3642.26072786 | 8 |  |
| 20261207-v9-rq4-effort-only-kev-cpu |  |  | 0 | 4 | 0 | 4 |  |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | 0.05659098 |  | 0 | 4 | 2650.43144917 | 4 |  |
| 20261207-v9-rq4-info-only | 0.26434842 |  | 8 | 10 | 539.70249365 | 12 |  |
| 20261210-v9-rq2-rq4-followup | 0.54617465 |  | 32 | 25 | 1315.86191498 | 40 |  |
| 20261210-v9-rq4-teacher-summary | 0.07191158 | 0.0006088 | 7 | 5 | 213.11340616 | 8 |  |
| 20261210-v9-rq4-supervision | 0.43082017 |  | 35 | 10 | 1453.0931546 | 26 |  |
| 20261210-v9-rq2-actions | 0.34124436 |  | 5 | 10 | 0.02323944 | 12 |  |
| 20261210-v9-rq3-seed44 | 0.22689602 |  | 9 | 5 | 3112.42555639 | 12 |  |
| 20261211-v9-rq1-simple-controls | 0.07974778 |  | 0 | 4 | 0.00479559 | 4 |  |

## 登记动作汇总（逐批位置合计）

| model | native_effort | generator_request_records | returned_effort_matched | returned_effort_different | returned_effort_not_reported | fixed_positions | fixed_position_valid_1 | fixed_position_valid_0 | fixed_position_missing_reward |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| glm-5.3-flash | high | 7780 | 0 | 0 | 7780 | 91 | 40 | 45 | 6 |
| glm-5.3-flash | low | 7621 | 0 | 0 | 7621 | 180 | 87 | 82 | 11 |
| glm-5.3-flash | max | 8099 | 0 | 0 | 8099 | 91 | 37 | 46 | 8 |
| gpt-6-luna | high | 11680 | 10616 | 0 | 1064 | 180 | 72 | 99 | 9 |
| gpt-6-luna | low | 7728 | 6718 | 0 | 1010 | 91 | 22 | 62 | 7 |
| gpt-6-luna | max | 5928 | 5382 | 0 | 546 | 91 | 35 | 44 | 12 |
| gpt-6-luna | medium | 205 | 164 | 0 | 41 | 2 | 2 | 0 | 0 |
| gpt-6-luna | none | 7 | 0 | 1 | 6 | 2 | 0 | 0 | 2 |
| gpt-6-luna | xhigh | 2791 | 2739 | 0 | 52 | 91 | 43 | 41 | 7 |
| gpt-6.1-terra | high | 9561 | 9350 | 0 | 211 | 180 | 119 | 54 | 7 |
| gpt-6.1-terra | low | 3068 | 2991 | 0 | 77 | 2 | 2 | 0 | 0 |
| gpt-6.1-terra | max | 6649 | 6406 | 6 | 237 | 2 | 2 | 0 | 0 |
| gpt-6.1-terra | medium | 2264 | 2225 | 0 | 39 | 2 | 2 | 0 | 0 |
| gpt-6.1-terra | none | 75 | 0 | 70 | 5 | 2 | 0 | 0 | 2 |
| gpt-6.1-terra | xhigh | 852 | 831 | 0 | 21 | 2 | 2 | 0 | 0 |

## 固定动作的官方评分与全部尝试参考费

| run_id | model | native_effort | positions | scored_positions | passed | failed | success_rate | reference_complete_scored_positions | passed_reference_complete | all_attempts_reference_usd_on_complete_scored_positions | mean_reference_usd_on_complete_scored_positions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-joint-paired | glm-5.3-flash | low | 87 | 78 | 42 | 36 | 0.53846154 | 59 | 36 | 1.51448315 | 0.02566921 |
| 20261112-v9-joint-paired | gpt-6-luna | high | 87 | 86 | 38 | 48 | 0.44186047 | 11 | 4 | 0.08534524 | 0.00775866 |
| 20261112-v9-joint-paired | gpt-6.1-terra | high | 87 | 86 | 63 | 23 | 0.73255814 | 52 | 39 | 3.9875014 | 0.07668272 |
| 20261108-v9-rq1-glm | glm-5.3-flash | low | 89 | 87 | 42 | 45 | 0.48275862 | 16 | 12 | 0.21674509 | 0.01354657 |
| 20261108-v9-rq1-glm | glm-5.3-flash | high | 89 | 83 | 38 | 45 | 0.45783133 | 8 | 5 | 0.14516521 | 0.01814565 |
| 20261108-v9-rq1-glm | glm-5.3-flash | max | 89 | 83 | 37 | 46 | 0.44578313 | 8 | 5 | 0.17929958 | 0.02241245 |
| 20261108-v9-rq1-glm | gpt-6-luna | low | 89 | 82 | 21 | 61 | 0.25609756 | 63 | 16 | 0.26179464 | 0.00415547 |
| 20261108-v9-rq1-glm | gpt-6-luna | high | 89 | 81 | 30 | 51 | 0.37037037 | 55 | 21 | 0.72475196 | 0.01317731 |
| 20261108-v9-rq1-glm | gpt-6-luna | max | 89 | 77 | 33 | 44 | 0.42857143 | 48 | 22 | 1.19847804 | 0.02496829 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | high | 89 | 83 | 52 | 31 | 0.62650602 | 58 | 34 | 6.820819 | 0.11760033 |
| 20261108-v9-rq1-glm | gpt-6-luna | xhigh | 89 | 82 | 42 | 40 | 0.51219512 | 50 | 26 | 0.99957308 | 0.01999146 |
| 20261111-v9-joint-followup | glm-5.3-flash | low | 2 | 2 | 1 | 1 | 0.5 | 1 | 1 | 0.00219704 | 0.00219704 |
| 20261111-v9-joint-followup | glm-5.3-flash | high | 2 | 2 | 2 | 0 | 1 | 1 | 1 | 0.02341415 | 0.02341415 |
| 20261111-v9-joint-followup | glm-5.3-flash | max | 2 | 0 | 0 | 0 |  | 0 | 0 |  |  |
| 20261111-v9-joint-followup | gpt-6-luna | low | 2 | 2 | 1 | 1 | 0.5 | 2 | 1 | 0.00584564 | 0.00292282 |
| 20261111-v9-joint-followup | gpt-6-luna | high | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.01336268 | 0.00668134 |
| 20261111-v9-joint-followup | gpt-6-luna | max | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.03233184 | 0.01616592 |
| 20261111-v9-joint-followup | gpt-6.1-terra | high | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.0947844 | 0.0473922 |
| 20261111-v9-joint-followup | gpt-6-luna | xhigh | 2 | 2 | 1 | 1 | 0.5 | 1 | 1 | 0.0024624 | 0.0024624 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | none | 2 | 0 | 0 | 0 |  | 0 | 0 |  |  |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | high | 2 | 2 | 2 | 0 | 1 | 0 | 0 |  |  |
| 20261210-v9-rq2-rq4-followup | glm-5.3-flash | low | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.00872788 | 0.00436394 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | high | 2 | 2 | 2 | 0 | 1 | 0 | 0 |  |  |
| 20261210-v9-rq2-actions | gpt-6-luna | medium | 2 | 2 | 2 | 0 | 1 | 0 | 0 |  |  |
| 20261210-v9-rq2-actions | gpt-6.1-terra | none | 2 | 0 | 0 | 0 |  | 0 | 0 |  |  |
| 20261210-v9-rq2-actions | gpt-6.1-terra | low | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.0239962 | 0.0119981 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | medium | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.023036 | 0.011518 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | max | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.2193178 | 0.1096589 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | xhigh | 2 | 2 | 2 | 0 | 1 | 2 | 2 | 0.0410026 | 0.0205013 |

## 逐批动作记录

| run_id | model | native_effort | generator_request_records | returned_effort_matched | returned_effort_different | returned_effort_not_reported | fixed_position_valid_1 | fixed_position_valid_0 | fixed_position_missing_reward |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | glm-5.3-flash | high | 1142 | 0 | 0 | 1142 | 0 | 0 | 0 |
| 20261112-v9-model-only | glm-5.3-flash | low | 1328 | 0 | 0 | 1328 | 0 | 0 | 0 |
| 20261112-v9-model-only | glm-5.3-flash | max | 4935 | 0 | 0 | 4935 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | high | 5176 | 4498 | 0 | 678 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | low | 3709 | 3142 | 0 | 567 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | max | 2943 | 2452 | 0 | 491 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | high | 2802 | 2726 | 0 | 76 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | low | 2630 | 2559 | 0 | 71 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | max | 3993 | 3865 | 6 | 122 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | glm-5.3-flash | high | 870 | 0 | 0 | 870 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | glm-5.3-flash | low | 3203 | 0 | 0 | 3203 | 42 | 36 | 9 |
| 20261112-v9-joint-paired | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | high | 2033 | 1833 | 0 | 200 | 38 | 48 | 1 |
| 20261112-v9-joint-paired | gpt-6-luna | low | 988 | 747 | 0 | 241 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | medium | 117 | 79 | 0 | 38 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | high | 2425 | 2358 | 0 | 67 | 63 | 23 | 1 |
| 20261112-v9-joint-paired | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | medium | 1950 | 1919 | 0 | 31 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | glm-5.3-flash | high | 5298 | 0 | 0 | 5298 | 38 | 45 | 6 |
| 20261108-v9-rq1-glm | glm-5.3-flash | low | 3011 | 0 | 0 | 3011 | 42 | 45 | 2 |
| 20261108-v9-rq1-glm | glm-5.3-flash | max | 3086 | 0 | 0 | 3086 | 37 | 46 | 6 |
| 20261108-v9-rq1-glm | gpt-6-luna | high | 4230 | 4059 | 0 | 171 | 30 | 51 | 8 |
| 20261108-v9-rq1-glm | gpt-6-luna | low | 2976 | 2775 | 0 | 201 | 21 | 61 | 7 |
| 20261108-v9-rq1-glm | gpt-6-luna | max | 2952 | 2898 | 0 | 54 | 33 | 44 | 12 |
| 20261108-v9-rq1-glm | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6-luna | xhigh | 2748 | 2698 | 0 | 50 | 42 | 40 | 7 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | high | 4088 | 4023 | 0 | 65 | 52 | 31 | 6 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | low | 430 | 424 | 0 | 6 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | max | 2636 | 2521 | 0 | 115 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | medium | 75 | 75 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | none | 65 | 0 | 64 | 1 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | xhigh | 819 | 798 | 0 | 21 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | glm-5.3-flash | high | 136 | 0 | 0 | 136 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | glm-5.3-flash | low | 47 | 0 | 0 | 47 | 1 | 1 | 0 |
| 20261111-v9-joint-followup | glm-5.3-flash | max | 49 | 0 | 0 | 49 | 0 | 0 | 2 |
| 20261111-v9-joint-followup | gpt-6-luna | high | 58 | 58 | 0 | 0 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | low | 42 | 41 | 0 | 1 | 1 | 1 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | max | 32 | 32 | 0 | 0 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | medium | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | xhigh | 33 | 32 | 0 | 1 | 1 | 1 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | high | 88 | 88 | 0 | 0 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | medium | 66 | 65 | 0 | 1 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | xhigh | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | glm-5.3-flash | high | 62 | 0 | 0 | 62 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6-luna | high | 14 | 13 | 0 | 1 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6.1-terra | high | 3 | 0 | 0 | 3 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6.1-terra | medium | 21 | 20 | 0 | 1 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | glm-5.3-flash | high | 45 | 0 | 0 | 45 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6-luna | high | 8 | 8 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6.1-terra | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6.1-terra | medium | 26 | 22 | 0 | 4 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261206-v9-rq3-subtask-kev-cpu | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | glm-5.3-flash | high | 3 | 0 | 0 | 3 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6-luna | high | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6-luna | medium | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6-luna | xhigh | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6.1-terra | high | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6.1-terra | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | glm-5.3-flash | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6-luna | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6.1-terra | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6.1-terra | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | glm-5.3-flash | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6-luna | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6-luna | medium | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6.1-terra | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6.1-terra | medium | 7 | 7 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | glm-5.3-flash | high | 30 | 0 | 0 | 30 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | glm-5.3-flash | max | 14 | 0 | 0 | 14 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6-luna | high | 16 | 16 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6-luna | max | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6-luna | medium | 22 | 22 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6.1-terra | high | 17 | 17 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6.1-terra | medium | 12 | 12 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261207-v9-rq4-info-only | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | glm-5.3-flash | high | 55 | 0 | 0 | 55 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | glm-5.3-flash | low | 19 | 0 | 0 | 19 | 2 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | glm-5.3-flash | max | 15 | 0 | 0 | 15 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | high | 45 | 34 | 0 | 11 | 2 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | medium | 35 | 34 | 0 | 1 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | none | 7 | 0 | 1 | 6 | 0 | 0 | 2 |
| 20261210-v9-rq2-rq4-followup | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | high | 54 | 54 | 0 | 0 | 2 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | medium | 43 | 43 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-rq4-followup | gpt-6.1-terra | xhigh | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | glm-5.3-flash | high | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6-luna | high | 18 | 18 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6.1-terra | high | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6.1-terra | medium | 16 | 16 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-teacher-summary | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | glm-5.3-flash | high | 50 | 0 | 0 | 50 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | glm-5.3-flash | low | 13 | 0 | 0 | 13 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6-luna | high | 55 | 53 | 0 | 2 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6-luna | low | 13 | 13 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6-luna | xhigh | 8 | 7 | 0 | 1 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6.1-terra | high | 49 | 49 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6.1-terra | max | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6.1-terra | medium | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6.1-terra | none | 6 | 0 | 2 | 4 | 0 | 0 | 0 |
| 20261210-v9-rq4-supervision | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | glm-5.3-flash | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6-luna | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6-luna | medium | 16 | 14 | 0 | 2 | 2 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | low | 8 | 8 | 0 | 0 | 2 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | max | 19 | 19 | 0 | 0 | 2 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | medium | 8 | 8 | 0 | 0 | 2 | 0 | 0 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | none | 4 | 0 | 4 | 0 | 0 | 0 | 2 |
| 20261210-v9-rq2-actions | gpt-6.1-terra | xhigh | 12 | 12 | 0 | 0 | 2 | 0 | 0 |
| 20261210-v9-rq3-seed44 | glm-5.3-flash | high | 88 | 0 | 0 | 88 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6-luna | high | 8 | 7 | 0 | 1 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6.1-terra | high | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6.1-terra | medium | 30 | 28 | 0 | 2 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261210-v9-rq3-seed44 | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | glm-5.3-flash | high | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | glm-5.3-flash | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6-luna | high | 8 | 8 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6-luna | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6.1-terra | high | 15 | 15 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6.1-terra | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261211-v9-rq1-simple-controls | gpt-6.1-terra | xhigh | 7 | 7 | 0 | 0 | 0 | 0 | 0 |

## K=1、K=2 与 K=3 模型池

| left_k | right_k | left_model_pool | right_model_pool | source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | 1 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna'] | 20261207-v9-rq4-effort-only | 1 | laya_trained_off | laya_effort_only_luna | 2 | 2 | 2 | 2 | 1 | 0.03054435 | 0.0033742 | 25.48611276 | 17.3999211 |
| 3 | 1 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna'] | 20261207-v9-rq4-effort-only | 2 | kev_trained_off | kev_effort_only_luna | 0 | 2 | 0 | 0 | 0 |  |  |  |  |
| 3 | 1 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna'] | 20261207-v9-rq4-effort-only-kev-cpu | 1 | kev_trained_off | kev_effort_only_luna | 0 | 2 | 0 | 0 | 0 |  |  |  |  |
| 3 | 1 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna'] | 20261207-v9-rq4-effort-only-kev-cpu-vm | 1 | kev_trained_off | kev_effort_only_luna | 2 | 2 | 2 | 2 | 2 | 0.0455176 | 0.01107338 | 1477.89097233 | 1172.54047683 |
| 3 | 2 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna', 'glm-5.3-flash'] | 20261210-v9-rq2-rq4-followup | 5 | laya_trained_off | laya_pool2_luna_glm | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.00608951 | 83.93022485 | 15.39706211 |
| 3 | 2 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna', 'gpt-6.1-terra'] | 20261210-v9-rq2-rq4-followup | 6 | laya_trained_off | laya_pool2_luna_terra | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.0152224 | 83.93022485 | 14.06050659 |
| 3 | 2 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['glm-5.3-flash', 'gpt-6.1-terra'] | 20261210-v9-rq2-rq4-followup | 7 | laya_trained_off | laya_pool2_glm_terra | 2 | 2 | 2 | 2 | 1 | 0.01758913 | 0.00599542 | 83.93022485 | 48.30220611 |
| 3 | 2 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna', 'glm-5.3-flash'] | 20261210-v9-rq2-rq4-followup | 12 | kev_trained_off | kev_pool2_luna_glm | 2 | 2 | 2 | 2 | 0 |  |  | 137.45826312 | 112.57123407 |
| 3 | 2 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['gpt-6-luna', 'gpt-6.1-terra'] | 20261210-v9-rq2-rq4-followup | 13 | kev_trained_off | kev_pool2_luna_terra | 2 | 2 | 2 | 2 | 2 | 0.0535598 | 0.00638204 | 137.45826312 | 97.73330336 |
| 3 | 2 | ['gpt-6-luna', 'glm-5.3-flash', 'gpt-6.1-terra'] | ['glm-5.3-flash', 'gpt-6.1-terra'] | 20261210-v9-rq2-rq4-followup | 14 | kev_trained_off | kev_pool2_glm_terra | 2 | 2 | 2 | 2 | 2 | 0.0535598 | 0.0366934 | 137.45826312 | 116.28226211 |

## 尚无结果

- 未报告的返回档位/物理后端身份
- 缺失的逐档能力与任务结果

## 运行

`PYTHONPATH=our-project/code/src python3 -m modelrouter.benchmark.research_results --root . --task-metadata our-project/results/benchmarks/rq5_task_metadata.json`

source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。

requesting_episode_* 是含该请求的整任务终局，不能作为动态单动作成功率；fixed_position_* 为固定动作策略。

固定动作费用采用评分有效且费用齐全的位置，累计全部尝试；动态动作归属费用为空。逐 Episode 的费用、未知请求数和路由耗时见 sources.per_episode。
