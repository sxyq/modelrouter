# RQ3 真实公开结果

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

## 同题同 seed 粒度比较

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261111-v9-joint-followup | 9 | laya_trained_on | laya_trained_task_start | 1 | 2 | 1 | 1 | 1 | 0.00779292 | 0.01836841 | 84.19666446 | 2.31360805 |
| 20261111-v9-joint-followup | 10 | laya_trained_on | laya_trained_phase | 2 | 2 | 2 | 2 | 1 | 0.00779292 | 0.01365537 | 93.31192777 | 14.57268243 |
| 20261111-v9-joint-followup | 14 | kev_trained_on | kev_trained_task_start | 2 | 2 | 2 | 2 | 2 | 0.0318371 | 0.031103 | 139.74823989 | 30.89312422 |
| 20261111-v9-joint-followup | 15 | kev_trained_on | kev_trained_phase | 1 | 2 | 1 | 1 | 1 | 0.0100474 | 0.0098763 | 50.15067529 | 39.89774558 |
| 20261111-v9-joint-followup |  | laya_trained_task_start | laya_trained_phase | 1 | 2 | 1 | 1 | 1 | 0.01836841 | 0.01365537 | 2.31360805 | 6.25125121 |
| 20261111-v9-joint-followup |  | kev_trained_task_start | kev_trained_phase | 1 | 2 | 1 | 1 | 1 | 0.0106916 | 0.0098763 | 15.89865755 | 39.89774558 |

## 尚无结果

- 原任务中真实子任务边界及决策前来源
- 固定条件下的真实子任务边界成对完整任务结果

## 运行

`python3 our-project/code/src/modelrouter/benchmark/research_results.py --root /Users/sunyiyang/Desktop/Project/路由`

source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。
