# RQ2 真实公开结果

reward 沿正式 CSV：有效 0/1 与缺分分列；official_reward 保留原官方分数。
请求、选择、费用及路由耗时包含原 CSV 累计的全部尝试；不新增 Trial。
对照只使用双方同题同 seed 有效且档位比较可用的位置；费用另取双方费用齐全子集。
各批及对照保留各自任务、权重和协议；跨表重复位置不可相加。
旧 SYNTHETIC 数值由真实汇总替换；空字段保留为空。

## 来源

| run_id | positions | valid_reward_1 | valid_reward_0 | missing_reward | per_episode_mtime |
| --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 2136 | 735 | 592 | 809 | 2026-12-04T16:51:22+08:00 |
| 20261112-v9-joint-paired | 957 | 284 | 199 | 474 | 2026-12-04T18:08:35+08:00 |
| 20261108-v9-rq1-glm | 1513 | 504 | 539 | 470 | 2026-12-02T02:54:58+08:00 |
| 20261111-v9-joint-followup | 54 | 42 | 2 | 10 | 2026-11-14T16:40:40+08:00 |

## 费用与路由计量（已报告部分）

| run_id | generator_known_reference_usd_known_sum | teacher_known_reference_usd_known_sum | unknown_provider_cost_requests_known_sum | reference_complete_positions | router_wall_s_known_sum | router_wall_s_reported_positions | complete_cost_usd |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 85.03951089 | 0.65066979 | 4049 | 490 | 433888.34180275 | 2136 |  |
| 20261112-v9-joint-paired | 28.35173408 | 0.09129763 | 1403 | 266 | 73251.76989937 | 957 |  |
| 20261108-v9-rq1-glm | 77.27677731 | 0.17624696 | 2397 | 552 | 107724.73651602 | 1513 |  |
| 20261111-v9-joint-followup | 0.727002 | 0.0070265 | 12 | 42 | 1392.55396566 | 54 |  |

## 动作覆盖

| run_id | model | native_effort | generator_request_records | returned_effort_matched | returned_effort_different | returned_effort_not_reported | fixed_position_valid_1 | fixed_position_valid_0 | fixed_position_missing_reward |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | glm-5.3-flash | high | 1054 | 0 | 0 | 1054 | 0 | 0 | 0 |
| 20261112-v9-model-only | glm-5.3-flash | low | 1243 | 0 | 0 | 1243 | 0 | 0 | 0 |
| 20261112-v9-model-only | glm-5.3-flash | max | 4776 | 0 | 0 | 4776 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | high | 4925 | 4279 | 0 | 646 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | low | 3566 | 3008 | 0 | 558 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | max | 2904 | 2425 | 0 | 479 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | high | 2785 | 2709 | 0 | 76 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | low | 2610 | 2539 | 0 | 71 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | max | 3955 | 3828 | 6 | 121 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-model-only | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | glm-5.3-flash | high | 704 | 0 | 0 | 704 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | glm-5.3-flash | low | 3203 | 0 | 0 | 3203 | 42 | 36 | 9 |
| 20261112-v9-joint-paired | glm-5.3-flash | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | high | 1940 | 1750 | 0 | 190 | 38 | 48 | 1 |
| 20261112-v9-joint-paired | gpt-6-luna | low | 915 | 678 | 0 | 237 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | medium | 106 | 69 | 0 | 37 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6-luna | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | high | 2292 | 2227 | 0 | 65 | 63 | 23 | 1 |
| 20261112-v9-joint-paired | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | medium | 1739 | 1710 | 0 | 29 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261112-v9-joint-paired | gpt-6.1-terra | xhigh | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | glm-5.3-flash | high | 5272 | 0 | 0 | 5272 | 38 | 45 | 6 |
| 20261108-v9-rq1-glm | glm-5.3-flash | low | 3011 | 0 | 0 | 3011 | 42 | 45 | 2 |
| 20261108-v9-rq1-glm | glm-5.3-flash | max | 3086 | 0 | 0 | 3086 | 37 | 46 | 6 |
| 20261108-v9-rq1-glm | gpt-6-luna | high | 4187 | 4020 | 0 | 167 | 29 | 51 | 9 |
| 20261108-v9-rq1-glm | gpt-6-luna | low | 2936 | 2738 | 0 | 198 | 21 | 61 | 7 |
| 20261108-v9-rq1-glm | gpt-6-luna | max | 2911 | 2860 | 0 | 51 | 33 | 43 | 13 |
| 20261108-v9-rq1-glm | gpt-6-luna | medium | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6-luna | xhigh | 2737 | 2687 | 0 | 50 | 41 | 40 | 8 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | high | 4082 | 4018 | 0 | 64 | 52 | 31 | 6 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | low | 426 | 420 | 0 | 6 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | max | 2596 | 2481 | 0 | 115 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | medium | 74 | 74 | 0 | 0 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | none | 65 | 0 | 64 | 1 | 0 | 0 | 0 |
| 20261108-v9-rq1-glm | gpt-6.1-terra | xhigh | 817 | 796 | 0 | 21 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | glm-5.3-flash | high | 113 | 0 | 0 | 113 | 1 | 0 | 1 |
| 20261111-v9-joint-followup | glm-5.3-flash | low | 47 | 0 | 0 | 47 | 1 | 0 | 1 |
| 20261111-v9-joint-followup | glm-5.3-flash | max | 32 | 0 | 0 | 32 | 0 | 0 | 2 |
| 20261111-v9-joint-followup | gpt-6-luna | high | 58 | 58 | 0 | 0 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | low | 37 | 36 | 0 | 1 | 1 | 1 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | max | 32 | 32 | 0 | 0 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | medium | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6-luna | xhigh | 33 | 32 | 0 | 1 | 1 | 0 | 1 |
| 20261111-v9-joint-followup | gpt-6.1-terra | high | 85 | 85 | 0 | 0 | 2 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | low | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | max | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | medium | 60 | 59 | 0 | 1 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | none | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20261111-v9-joint-followup | gpt-6.1-terra | xhigh | 13 | 13 | 0 | 0 | 0 | 0 | 0 |

## 尚无结果

- 未报告的返回档位/物理后端身份
- 登记但没有真实生成请求的动作
- 缺失的逐档能力与任务结果

## 运行

`python3 our-project/code/src/modelrouter/benchmark/research_results.py --root /Users/sunyiyang/Desktop/Project/路由`

source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。

requesting_episode_* 是含该请求的整任务终局，不能作为动态单动作成功率；fixed_position_* 为固定动作策略。

动作归属费用为空；逐 Episode 的费用、未知请求数和路由耗时取 sources.per_episode 原字段。
