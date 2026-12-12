# RQ3 真实公开结果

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

## 同题同 seed 粒度比较

| source_batch | source_comparison_record | left | right | scored_pairs | declared_common_task_seeds | left_reward_1 | right_reward_1 | reference_known_pairs | left_reference_known_pairs_usd | right_reference_known_pairs_usd | left_router_wall_s_sum | right_router_wall_s_sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261111-v9-joint-followup | 9 | laya_trained_on | laya_trained_task_start | 2 | 2 | 2 | 2 | 1 | 0.00779292 | 0.01836841 | 93.31192777 | 16.32503164 |
| 20261111-v9-joint-followup | 10 | laya_trained_on | laya_trained_phase | 2 | 2 | 2 | 2 | 1 | 0.00779292 | 0.01365537 | 93.31192777 | 14.57268243 |
| 20261111-v9-joint-followup | 14 | kev_trained_on | kev_trained_task_start | 2 | 2 | 2 | 2 | 2 | 0.0318371 | 0.031103 | 139.74823989 | 30.89312422 |
| 20261111-v9-joint-followup | 15 | kev_trained_on | kev_trained_phase | 2 | 2 | 2 | 2 | 1 | 0.0100474 | 0.0098763 | 139.74823989 | 296.64335003 |
| 20261206-v9-rq3-subtask | 1 | laya_trained_subtask | laya_trained_task_start | 2 | 2 | 2 | 2 | 0 |  |  | 18.02331345 | 28.76556588 |
| 20261206-v9-rq3-subtask | 2 | kev_trained_subtask | kev_trained_task_start | 2 | 2 | 2 | 2 | 1 | 0.0175634 | 0.0253614 | 1836.56865421 | 1565.32335417 |
| 20261206-v9-rq3-subtask-kev-cpu | 1 | laya_trained_subtask | laya_trained_task_start | 2 | 2 | 2 | 2 | 0 |  |  | 4.70698256 | 12.44537256 |
| 20261206-v9-rq3-subtask-kev-cpu | 2 | kev_trained_subtask | kev_trained_task_start | 2 | 2 | 2 | 2 | 0 |  |  | 925.18530858 | 700.313412 |
| 20261210-v9-rq3-seed44 | 1 | laya_trained_subtask | laya_trained_task_start | 3 | 3 | 3 | 3 | 0 |  |  | 130.16775121 | 57.65177724 |
| 20261210-v9-rq3-seed44 | 2 | kev_trained_subtask | kev_trained_task_start | 3 | 3 | 3 | 3 | 1 | 0.0092326 | 0.010266 | 1838.81207848 | 1085.79394947 |
| 20261111-v9-joint-followup |  | laya_trained_task_start | laya_trained_phase | 2 | 2 | 2 | 2 | 1 | 0.01836841 | 0.01365537 | 16.32503164 | 14.57268243 |
| 20261111-v9-joint-followup |  | kev_trained_task_start | kev_trained_phase | 2 | 2 | 2 | 2 | 1 | 0.0106916 | 0.0098763 | 30.89312422 | 296.64335003 |

## 真实子任务边界与决策前来源

| source_batch | task_id | policy | seed | reward | official_reward | technical_fault | subtask_boundary_status | implemented_subtask_ids | subtask_boundaries | subtask_source | router_call_count | generation_count | reference_cost_usd | generator_known_reference_usd | generator_requests | provider_retry_count | router_wall_s | attempts_wall_s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-joint-paired | modernize-scientific-stack | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | modernize-scientific-stack | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | overfull-hbox | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | overfull-hbox | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 15 | 15 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | adaptive-rejection-sampler | laya_trained_on | 43 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 15 | 14 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | adaptive-rejection-sampler | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 18 | 18 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | build-cython-ext | laya_trained_on | 43 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 19 | 18 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | build-cython-ext | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 11 | 10 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | build-pmars | laya_trained_on | 43 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 15 | 14 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | build-pmars | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 14 | 14 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | cancel-async-tasks | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | cancel-async-tasks | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | chess-best-move | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | chess-best-move | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | cobol-modernization | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | cobol-modernization | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | configure-git-webserver | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | configure-git-webserver | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | count-dataset-tokens | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | count-dataset-tokens | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | crack-7z-hash | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | crack-7z-hash | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 9 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | db-wal-recovery | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | db-wal-recovery | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | extract-elf | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | extract-elf | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | fix-code-vulnerability | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | fix-code-vulnerability | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | fix-git | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | fix-git | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | gcode-to-text | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | gcode-to-text | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 22 | 22 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | git-leak-recovery | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 9 | 9 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | git-leak-recovery | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | git-multibranch | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | git-multibranch | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | gpt2-codegolf | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | gpt2-codegolf | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 9 | 9 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | headless-terminal | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | headless-terminal | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | hf-model-inference | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | hf-model-inference | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | kv-store-grpc | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | kv-store-grpc | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | largest-eigenval | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | largest-eigenval | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | log-summary-date-ranges | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | log-summary-date-ranges | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | make-doom-for-mips | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | make-doom-for-mips | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 22 | 21 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | merge-diff-arc-agi-task | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | merge-diff-arc-agi-task | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 23 | 23 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | model-extraction-relu-logits | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | model-extraction-relu-logits | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 14 | 14 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | multi-source-data-merger | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | multi-source-data-merger | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | nginx-request-logging | laya_trained_on | 43 |  |  |  | NO_SUBTASK_TRANSITION_OBSERVED | ['nginx-01-install'] |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | nginx-request-logging | kev_trained_on | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['nginx-01-install', 'nginx-06-config-validation'] | [{'from': 'nginx-01-install', 'to': 'nginx-06-config-validation', 'generation': 2}] |  | 4 | 4 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | password-recovery | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | password-recovery | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | polyglot-c-py | laya_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | polyglot-c-py | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | polyglot-rust-c | laya_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 1 | 1 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | polyglot-rust-c | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | prove-plus-comm | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 10 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | prove-plus-comm | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | pypi-server | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | pypi-server | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | pytorch-model-cli | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | pytorch-model-cli | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 19 | 19 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | pytorch-model-recovery | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | pytorch-model-recovery | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | qemu-alpine-ssh | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | qemu-alpine-ssh | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | qemu-startup | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | qemu-startup | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | query-optimize | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | query-optimize | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 9 | 9 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | raman-fitting | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | raman-fitting | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 9 | 9 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sanitize-git-repo | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sanitize-git-repo | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sparql-university | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sparql-university | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sqlite-db-truncate | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sqlite-db-truncate | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sqlite-with-gcov | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sqlite-with-gcov | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | torch-pipeline-parallelism | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | torch-pipeline-parallelism | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | torch-tensor-parallelism | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | torch-tensor-parallelism | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | tune-mjcf | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 11 | 9 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | tune-mjcf | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 14 | 14 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | vulnerable-secret | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | vulnerable-secret | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | write-compressor | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | write-compressor | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | break-filter-js-from-html | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | break-filter-js-from-html | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 28 | 28 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | caffe-cifar-10 | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | caffe-cifar-10 | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 35 | 35 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | code-from-image | laya_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 21 | 21 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | code-from-image | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | constraints-scheduling | laya_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 3 | 3 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | constraints-scheduling | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 3 | 3 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | financial-document-processor | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | financial-document-processor | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | large-scale-text-editing | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | large-scale-text-editing | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 9 | 9 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | custom-memory-heap-crash | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | custom-memory-heap-crash | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | dna-assembly | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | dna-assembly | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 4 | 2 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | dna-insert | laya_trained_on | 43 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | dna-insert | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | extract-moves-from-video | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | extract-moves-from-video | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 23 | 23 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | feal-differential-cryptanalysis | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | feal-differential-cryptanalysis | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | feal-linear-cryptanalysis | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | feal-linear-cryptanalysis | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 27 | 27 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | filter-js-from-html | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | filter-js-from-html | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | llm-inference-batching-scheduler | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | llm-inference-batching-scheduler | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mailman | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 5 | 3 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mailman | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 4 | 2 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | make-mips-interpreter | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | make-mips-interpreter | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mcmc-sampling-stan | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mcmc-sampling-stan | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 28 | 28 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mteb-retrieve | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mteb-retrieve | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 3 | 1 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | path-tracing | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | path-tracing | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 15 | 15 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | path-tracing-reverse | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | path-tracing-reverse | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | protein-assembly | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | protein-assembly | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | rstan-to-pystan | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | rstan-to-pystan | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 23 | 23 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | compile-compcert | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | compile-compcert | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 10 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | schemelike-metacircular-eval | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 3 | 1 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | schemelike-metacircular-eval | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 17 | 17 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | bn-fit-modify | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | bn-fit-modify | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | circuit-fibsqrt | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | circuit-fibsqrt | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | distribution-search | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | distribution-search | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | fix-ocaml-gc | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | fix-ocaml-gc | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 30 | 30 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | install-windows-3.11 | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | install-windows-3.11 | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 10 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mteb-leaderboard | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | mteb-leaderboard | kev_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | portfolio-optimization | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 3 | 1 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | portfolio-optimization | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | regex-chess | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | regex-chess | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | reshard-c4-data | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | reshard-c4-data | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | train-fasttext | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | train-fasttext | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 75 | 75 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | video-processing | laya_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | video-processing | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 14 | 14 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | winning-avg-corewars | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | winning-avg-corewars | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sam-cell-seg | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | sam-cell-seg | kev_trained_on | 43 | 0 | 0 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | build-pov-ray | laya_trained_on | 43 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261112-v9-joint-paired | build-pov-ray | kev_trained_on | 43 | 1 | 1 |  | NOT_RECORDED |  |  |  | 17 | 17 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | modernize-scientific-stack | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | modernize-scientific-stack | kev_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | overfull-hbox | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | overfull-hbox | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 15 | 14 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | adaptive-rejection-sampler | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | adaptive-rejection-sampler | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | build-cython-ext | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | build-cython-ext | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 3 | 3 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | build-pmars | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 6 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | build-pmars | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 25 | 25 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | cancel-async-tasks | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | cancel-async-tasks | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 8 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | chess-best-move | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | chess-best-move | kev_trained_on | 42 |  | 0 | ROUTER_DECISION_TIMEOUT | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | cobol-modernization | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | cobol-modernization | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 22 | 21 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | configure-git-webserver | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | configure-git-webserver | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | count-dataset-tokens | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 13 | 12 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | count-dataset-tokens | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 25 | 25 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | crack-7z-hash | laya_trained_on | 42 |  | 0 | ROUTER_BEFORE_GENERATION_TIMEOUT | NOT_RECORDED |  |  |  | 0 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | crack-7z-hash | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 16 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | db-wal-recovery | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 8 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | db-wal-recovery | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | extract-elf | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | extract-elf | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 19 | 19 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | fix-code-vulnerability | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | fix-code-vulnerability | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | fix-git | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | fix-git | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | gcode-to-text | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | gcode-to-text | kev_trained_on | 42 |  | 0 | ROUTER_DECISION_TIMEOUT | NOT_RECORDED |  |  |  | 13 | 13 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | git-leak-recovery | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | git-leak-recovery | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | git-multibranch | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 18 | 18 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | git-multibranch | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | gpt2-codegolf | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | gpt2-codegolf | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | headless-terminal | laya_trained_on | 42 |  | 0 | ROUTER_BEFORE_GENERATION_TIMEOUT | NOT_RECORDED |  |  |  | 0 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | headless-terminal | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 7 | 5 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | hf-model-inference | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | hf-model-inference | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | kv-store-grpc | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | kv-store-grpc | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | largest-eigenval | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | largest-eigenval | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | log-summary-date-ranges | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | log-summary-date-ranges | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | make-doom-for-mips | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | make-doom-for-mips | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 28 | 27 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | merge-diff-arc-agi-task | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | merge-diff-arc-agi-task | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | model-extraction-relu-logits | laya_trained_on | 42 |  | 0 | PROVIDER_OUTPUT_BUDGET_EXCEEDED | NOT_RECORDED |  |  |  | 2 | 2 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | model-extraction-relu-logits | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 3 | 2 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | multi-source-data-merger | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | multi-source-data-merger | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | nginx-request-logging | laya_trained_on | 42 |  | 0 | ROUTER_BEFORE_GENERATION_TIMEOUT | NOT_RECORDED |  |  |  | 0 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | nginx-request-logging | kev_trained_on | 42 |  |  |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['nginx-01-install', 'nginx-07-http-validation'] | [{'from': 'nginx-01-install', 'to': 'nginx-07-http-validation', 'generation': 2}] |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | openssl-selfsigned-cert | laya_trained_on | 42 |  |  |  | NO_SUBTASK_TRANSITION_OBSERVED | ['openssl-01-directory'] |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | openssl-selfsigned-cert | kev_trained_on | 42 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script', 'openssl-05-verification'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}, {'from': 'openssl-06-script', 'to': 'openssl-05-verification', 'generation': 6}] |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | password-recovery | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | password-recovery | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | polyglot-c-py | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | polyglot-c-py | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 14 | 14 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | polyglot-rust-c | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 4 | 3 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | polyglot-rust-c | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 19 | 18 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | prove-plus-comm | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 15 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | prove-plus-comm | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | pypi-server | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | pypi-server | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 19 | 19 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | pytorch-model-cli | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | pytorch-model-cli | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 20 | 20 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | pytorch-model-recovery | laya_trained_on | 42 |  |  | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | pytorch-model-recovery | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 9 | 9 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | qemu-alpine-ssh | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | qemu-alpine-ssh | kev_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 32 | 31 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | qemu-startup | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | qemu-startup | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 18 | 18 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | query-optimize | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | query-optimize | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 21 | 21 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | raman-fitting | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | raman-fitting | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | regex-log | laya_trained_on | 42 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | regex-log | kev_trained_on | 42 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sanitize-git-repo | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sanitize-git-repo | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 19 | 19 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sparql-university | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sparql-university | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sqlite-db-truncate | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sqlite-db-truncate | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sqlite-with-gcov | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sqlite-with-gcov | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | torch-pipeline-parallelism | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | torch-pipeline-parallelism | kev_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | torch-tensor-parallelism | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | torch-tensor-parallelism | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 15 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | tune-mjcf | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | tune-mjcf | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 21 | 21 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | vulnerable-secret | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | vulnerable-secret | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | write-compressor | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | write-compressor | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | break-filter-js-from-html | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | break-filter-js-from-html | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 15 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | caffe-cifar-10 | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | caffe-cifar-10 | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 14 | 14 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | code-from-image | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | code-from-image | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 19 | 19 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | constraints-scheduling | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 3 | 3 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | constraints-scheduling | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | financial-document-processor | laya_trained_on | 42 |  |  | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | financial-document-processor | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 25 | 25 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | large-scale-text-editing | laya_trained_on | 42 |  | 0 | ROUTER_DECISION_TIMEOUT | NOT_RECORDED |  |  |  | 1 | 1 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | large-scale-text-editing | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 25 | 24 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | custom-memory-heap-crash | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | custom-memory-heap-crash | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 20 | 20 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | dna-assembly | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | dna-assembly | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 36 | 36 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | dna-insert | laya_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | dna-insert | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | extract-moves-from-video | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | extract-moves-from-video | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 22 | 22 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | feal-differential-cryptanalysis | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | feal-differential-cryptanalysis | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 14 | 13 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | feal-linear-cryptanalysis | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | feal-linear-cryptanalysis | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | filter-js-from-html | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | filter-js-from-html | kev_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 15 | 14 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | llm-inference-batching-scheduler | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 7 | 7 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | llm-inference-batching-scheduler | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 31 | 31 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mailman | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mailman | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 39 | 38 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | make-mips-interpreter | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 16 | 16 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | make-mips-interpreter | kev_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 16 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mcmc-sampling-stan | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 11 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mcmc-sampling-stan | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 31 | 31 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mteb-retrieve | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mteb-retrieve | kev_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | path-tracing | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 3 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | path-tracing | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | path-tracing-reverse | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 16 | 16 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | path-tracing-reverse | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | protein-assembly | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 3 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | protein-assembly | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 20 | 20 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | rstan-to-pystan | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 2 | 1 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | rstan-to-pystan | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | compile-compcert | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 47 | 47 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | compile-compcert | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 16 | 16 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | schemelike-metacircular-eval | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 18 | 18 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | schemelike-metacircular-eval | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 3 | 3 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | bn-fit-modify | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 8 | 8 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | bn-fit-modify | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 12 | 12 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | circuit-fibsqrt | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 2 | 2 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | circuit-fibsqrt | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | distribution-search | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | distribution-search | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 5 | 5 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | fix-ocaml-gc | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | fix-ocaml-gc | kev_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | install-windows-3.11 | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 16 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | install-windows-3.11 | kev_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 28 | 28 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mteb-leaderboard | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 36 | 36 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | mteb-leaderboard | kev_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 11 | 11 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | portfolio-optimization | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 1 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | portfolio-optimization | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | regex-chess | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 2 | 2 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | regex-chess | kev_trained_on | 42 |  | 0 | PROVIDER_RETRY_DEADLINE | NOT_RECORDED |  |  |  | 7 | 6 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | reshard-c4-data | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 0 | 0 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | reshard-c4-data | kev_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 37 | 37 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | train-fasttext | laya_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 41 | 41 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | train-fasttext | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 42 | 42 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | video-processing | laya_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 10 | 10 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | video-processing | kev_trained_on | 42 | 0 | 0 |  | NOT_RECORDED |  |  |  | 70 | 69 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | winning-avg-corewars | laya_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 1 | 1 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | winning-avg-corewars | kev_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 15 | 15 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sam-cell-seg | laya_trained_on | 42 |  |  |  | NOT_RECORDED |  |  |  | 10 | 9 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | sam-cell-seg | kev_trained_on | 42 |  |  | VERIFIER_REPORT_ABSENT | NOT_RECORDED |  |  |  | 37 | 37 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | build-pov-ray | laya_trained_on | 42 | 1 | 1 |  | NOT_RECORDED |  |  |  | 32 | 32 |  |  |  |  |  |  |
| 20261108-v9-rq1-glm | build-pov-ray | kev_trained_on | 42 |  |  | PROVIDER_REQUEST_FAILED | NOT_RECORDED |  |  |  | 24 | 24 |  |  |  |  |  |  |
| 20261111-v9-joint-followup | openssl-selfsigned-cert | laya_trained_on | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-03-certificate', 'openssl-05-verification', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-03-certificate', 'generation': 3}, {'from': 'openssl-03-certificate', 'to': 'openssl-05-verification', 'generation': 5}, {'from': 'openssl-05-verification', 'to': 'openssl-06-script', 'generation': 7}] |  | 12 | 12 | 0.00779292 | 0.00703792 | 12 | 0 | 84.19666446 | 553.155179 |
| 20261111-v9-joint-followup | openssl-selfsigned-cert | kev_trained_on | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 4 | 4 | 0.0100474 | 0.0098278 | 4 | 0 | 50.15067529 | 396.359101 |
| 20261111-v9-joint-followup | openssl-selfsigned-cert | laya_trained_task_start | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-03-certificate', 'openssl-06-script', 'openssl-05-verification'] | [{'from': 'openssl-01-directory', 'to': 'openssl-03-certificate', 'generation': 3}, {'from': 'openssl-03-certificate', 'to': 'openssl-06-script', 'generation': 6}, {'from': 'openssl-06-script', 'to': 'openssl-05-verification', 'generation': 13}] |  | 1 | 16 | 0.01836841 | 0.01836841 | 16 | 0 | 2.31360805 | 674.384456 |
| 20261111-v9-joint-followup | openssl-selfsigned-cert | laya_trained_phase | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-02-key', 'openssl-03-certificate', 'openssl-06-script', 'openssl-05-verification'] | [{'from': 'openssl-01-directory', 'to': 'openssl-02-key', 'generation': 2}, {'from': 'openssl-02-key', 'to': 'openssl-03-certificate', 'generation': 3}, {'from': 'openssl-03-certificate', 'to': 'openssl-06-script', 'generation': 7}, {'from': 'openssl-06-script', 'to': 'openssl-05-verification', 'generation': 8}] |  | 5 | 11 | 0.01365537 | 0.01318847 | 11 | 0 | 6.25125121 | 459.862754 |
| 20261111-v9-joint-followup | openssl-selfsigned-cert | kev_trained_task_start | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 1 | 5 | 0.0106916 | 0.0106916 | 5 | 0 | 15.89865755 | 235.499852 |
| 20261111-v9-joint-followup | openssl-selfsigned-cert | kev_trained_phase | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 3 | 4 | 0.0098763 | 0.009624 | 4 | 0 | 39.89774558 | 248.425207 |
| 20261111-v9-joint-followup | regex-log | laya_trained_on | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 7 | 7 | 0.0168728 | 0.0163944 | 7 | 0 | 9.11526331 | 685.287401 |
| 20261111-v9-joint-followup | regex-log | kev_trained_on | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 7 | 7 | 0.0217897 | 0.0213026 | 7 | 0 | 89.5975646 | 420.472399 |
| 20261111-v9-joint-followup | regex-log | laya_trained_task_start | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 10 |  | 0.01833072 | 13 | 0 | 14.01142359 | 483.137722 |
| 20261111-v9-joint-followup | regex-log | laya_trained_phase | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 5 | 7 |  | 0.01509794 | 7 | 0 | 8.32143123 | 453.426377 |
| 20261111-v9-joint-followup | regex-log | kev_trained_task_start | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 6 | 0.0204114 | 0.0204114 | 6 | 0 | 14.99446667 | 323.84153 |
| 20261111-v9-joint-followup | regex-log | kev_trained_phase | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 3 | 6 |  | 0.0291386 | 11 | 0 | 256.74560446 | 652.530967 |
| 20261206-v9-rq3-subtask | openssl-selfsigned-cert | laya_trained_task_start | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script', 'openssl-03-certificate'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 8}, {'from': 'openssl-06-script', 'to': 'openssl-03-certificate', 'generation': 15}] |  | 1 | 21 |  | 0.01578409 | 24 | 89 | 22.98872019 | 3638.843728 |
| 20261206-v9-rq3-subtask | openssl-selfsigned-cert | kev_trained_task_start | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 1 | 4 | 0.0253614 | 0.0253614 | 4 | 0 | 942.04535591 | 1293.756324 |
| 20261206-v9-rq3-subtask | openssl-selfsigned-cert | laya_trained_subtask | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 2 | 2 |  | 0.0017652 | 5 | 85 | 11.02286348 | 2955.220936 |
| 20261206-v9-rq3-subtask | openssl-selfsigned-cert | kev_trained_subtask | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 2 | 4 | 0.0175634 | 0.0175634 | 4 | 0 | 925.80384991 | 1216.146805 |
| 20261206-v9-rq3-subtask | regex-log | laya_trained_task_start | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 11 |  | 0.00870752 | 15 | 92 | 5.77684568 | 4279.066587 |
| 20261206-v9-rq3-subtask | regex-log | kev_trained_task_start | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 5 |  | 0.0245098 | 6 | 13 | 623.27799826 | 1194.090067 |
| 20261206-v9-rq3-subtask | regex-log | laya_trained_subtask | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 32 |  | 0.06428702 | 35 | 88 | 7.00044997 | 4126.668033 |
| 20261206-v9-rq3-subtask | regex-log | kev_trained_subtask | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 7 | 0.0252206 | 0.0252206 | 7 | 0 | 910.76480429 | 1607.938893 |
| 20261206-v9-rq3-subtask-kev-cpu | openssl-selfsigned-cert | laya_trained_task_start | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script', 'openssl-03-certificate'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 6}, {'from': 'openssl-06-script', 'to': 'openssl-03-certificate', 'generation': 14}] |  | 1 | 19 | 0.01670461 | 0.01670461 | 19 | 0 | 6.6126379 | 313.424244 |
| 20261206-v9-rq3-subtask-kev-cpu | openssl-selfsigned-cert | kev_trained_task_start | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 1 | 5 |  | 0.016115 | 6 | 26 | 352.24234278 | 1354.034333 |
| 20261206-v9-rq3-subtask-kev-cpu | openssl-selfsigned-cert | laya_trained_subtask | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 2 | 9 |  | 0.00612752 | 9 | 5 | 2.71500009 | 449.765588 |
| 20261206-v9-rq3-subtask-kev-cpu | openssl-selfsigned-cert | kev_trained_subtask | 43 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 2 | 4 |  | 0.0103084 | 5 | 24 | 575.81466591 | 1593.356055 |
| 20261206-v9-rq3-subtask-kev-cpu | regex-log | laya_trained_task_start | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 6 |  | 0.00583946 | 6 | 6 | 5.83273467 | 649.129049 |
| 20261206-v9-rq3-subtask-kev-cpu | regex-log | kev_trained_task_start | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 7 |  | 0.0196406 | 8 | 24 | 348.07106922 | 1387.186211 |
| 20261206-v9-rq3-subtask-kev-cpu | regex-log | laya_trained_subtask | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 19 | 0.03564732 | 0.03564732 | 19 | 0 | 1.99198247 | 612.249916 |
| 20261206-v9-rq3-subtask-kev-cpu | regex-log | kev_trained_subtask | 43 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 6 |  | 0.0215932 | 7 | 24 | 349.37064268 | 1299.57269 |
| 20261210-v9-rq4-teacher-summary | openssl-selfsigned-cert | laya_trained_on | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 3}] |  | 5 | 5 |  |  |  |  |  |  |
| 20261210-v9-rq4-teacher-summary | openssl-selfsigned-cert | kev_trained_on | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 3 | 3 |  |  |  |  |  |  |
| 20261210-v9-rq4-teacher-summary | regex-log | laya_trained_on | 44 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 6 | 6 |  |  |  |  |  |  |
| 20261210-v9-rq4-teacher-summary | regex-log | kev_trained_on | 44 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 4 | 4 |  |  |  |  |  |  |
| 20261210-v9-rq3-seed44 | nginx-request-logging | laya_trained_task_start | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['nginx-01-install', 'nginx-04-error-page', 'nginx-06-config-validation', 'nginx-07-http-validation', 'nginx-06-config-validation', 'nginx-07-http-validation', 'nginx-06-config-validation', 'nginx-07-http-validation', 'nginx-06-config-validation'] | [{'from': 'nginx-01-install', 'to': 'nginx-04-error-page', 'generation': 5}, {'from': 'nginx-04-error-page', 'to': 'nginx-06-config-validation', 'generation': 6}, {'from': 'nginx-06-config-validation', 'to': 'nginx-07-http-validation', 'generation': 8}, {'from': 'nginx-07-http-validation', 'to': 'nginx-06-config-validation', 'generation': 10}, {'from': 'nginx-06-config-validation', 'to': 'nginx-07-http-validation', 'generation': 11}, {'from': 'nginx-07-http-validation', 'to': 'nginx-06-config-validation', 'generation': 12}, {'from': 'nginx-06-config-validation', 'to': 'nginx-07-http-validation', 'generation': 13}, {'from': 'nginx-07-http-validation', 'to': 'nginx-06-config-validation', 'generation': 14}] |  | 1 | 15 | 0.00909495 | 0.00909495 | 15 | 0 | 16.67645369 | 336.585631 |
| 20261210-v9-rq3-seed44 | nginx-request-logging | kev_trained_task_start | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['nginx-01-install', 'nginx-07-http-validation'] | [{'from': 'nginx-01-install', 'to': 'nginx-07-http-validation', 'generation': 2}] |  | 1 | 3 | 0.010266 | 0.010266 | 3 | 0 | 302.01308004 | 436.283512 |
| 20261210-v9-rq3-seed44 | nginx-request-logging | laya_trained_subtask | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['nginx-01-install', 'nginx-04-error-page', 'nginx-07-http-validation'] | [{'from': 'nginx-01-install', 'to': 'nginx-04-error-page', 'generation': 4}, {'from': 'nginx-04-error-page', 'to': 'nginx-07-http-validation', 'generation': 5}] |  | 3 | 7 |  | 0.00890907 | 7 | 3 | 63.0835294 | 599.434984 |
| 20261210-v9-rq3-seed44 | nginx-request-logging | kev_trained_subtask | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['nginx-01-install', 'nginx-07-http-validation'] | [{'from': 'nginx-01-install', 'to': 'nginx-07-http-validation', 'generation': 2}] |  | 2 | 3 | 0.0092326 | 0.0092326 | 3 | 0 | 686.28796679 | 839.199434 |
| 20261210-v9-rq3-seed44 | openssl-selfsigned-cert | laya_trained_task_start | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 5}] |  | 1 | 21 | 0.01845225 | 0.01845225 | 21 | 0 | 15.11150033 | 409.763663 |
| 20261210-v9-rq3-seed44 | openssl-selfsigned-cert | kev_trained_task_start | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 1 | 3 | 0.0090666 | 0.0090666 | 3 | 0 | 296.05835338 | 430.476081 |
| 20261210-v9-rq3-seed44 | openssl-selfsigned-cert | laya_trained_subtask | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 2 | 4 |  | 0.0021153 | 4 | 10 | 39.49704337 | 539.53261 |
| 20261210-v9-rq3-seed44 | openssl-selfsigned-cert | kev_trained_subtask | 44 | 1 | 1 |  | OBSERVED_FROM_SUCCESSFUL_TOOL_TARGETS | ['openssl-01-directory', 'openssl-06-script'] | [{'from': 'openssl-01-directory', 'to': 'openssl-06-script', 'generation': 2}] |  | 2 | 3 |  | 0.0088722 | 3 | 8 | 667.36418229 | 966.764059 |
| 20261210-v9-rq3-seed44 | regex-log | laya_trained_task_start | 44 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 26 |  | 0.07875503 | 29 | 24 | 25.86382322 | 1955.544445 |
| 20261210-v9-rq3-seed44 | regex-log | kev_trained_task_start | 44 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 8 |  | 0.0207616 | 9 | 24 | 487.72251605 | 1388.98913 |
| 20261210-v9-rq3-seed44 | regex-log | laya_trained_subtask | 44 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 20 |  | 0.03556942 | 21 | 33 | 27.58717844 | 1425.710746 |
| 20261210-v9-rq3-seed44 | regex-log | kev_trained_subtask | 44 | 1 | 1 |  | NO_INTERNAL_SUBTASKS_IN_OFFICIAL_INSTRUCTION |  |  |  | 1 | 8 |  | 0.015801 | 9 | 24 | 485.15992941 | 1343.72158 |

## 真实子任务边界与整任务对照

| source_batch | left | right | task_id | seed | valid_pair | left_reward | left_official_reward | left_technical_fault | left_reference_cost_usd | left_router_wall_s | left_generator_requests | right_reward | right_official_reward | right_technical_fault | right_reference_cost_usd | right_router_wall_s | right_generator_requests |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261206-v9-rq3-subtask | laya_trained_subtask | laya_trained_task_start | openssl-selfsigned-cert | 43 | True | 1 | 1 |  |  | 11.02286348 | 5 | 1 | 1 |  |  | 22.98872019 | 24 |
| 20261206-v9-rq3-subtask | laya_trained_subtask | laya_trained_task_start | regex-log | 43 | True | 1 | 1 |  |  | 7.00044997 | 35 | 1 | 1 |  |  | 5.77684568 | 15 |
| 20261206-v9-rq3-subtask | kev_trained_subtask | kev_trained_task_start | openssl-selfsigned-cert | 43 | True | 1 | 1 |  | 0.0175634 | 925.80384991 | 4 | 1 | 1 |  | 0.0253614 | 942.04535591 | 4 |
| 20261206-v9-rq3-subtask | kev_trained_subtask | kev_trained_task_start | regex-log | 43 | True | 1 | 1 |  | 0.0252206 | 910.76480429 | 7 | 1 | 1 |  |  | 623.27799826 | 6 |
| 20261206-v9-rq3-subtask-kev-cpu | laya_trained_subtask | laya_trained_task_start | openssl-selfsigned-cert | 43 | True | 1 | 1 |  |  | 2.71500009 | 9 | 1 | 1 |  | 0.01670461 | 6.6126379 | 19 |
| 20261206-v9-rq3-subtask-kev-cpu | laya_trained_subtask | laya_trained_task_start | regex-log | 43 | True | 1 | 1 |  | 0.03564732 | 1.99198247 | 19 | 1 | 1 |  |  | 5.83273467 | 6 |
| 20261206-v9-rq3-subtask-kev-cpu | kev_trained_subtask | kev_trained_task_start | openssl-selfsigned-cert | 43 | True | 1 | 1 |  |  | 575.81466591 | 5 | 1 | 1 |  |  | 352.24234278 | 6 |
| 20261206-v9-rq3-subtask-kev-cpu | kev_trained_subtask | kev_trained_task_start | regex-log | 43 | True | 1 | 1 |  |  | 349.37064268 | 7 | 1 | 1 |  |  | 348.07106922 | 8 |
| 20261210-v9-rq3-seed44 | laya_trained_subtask | laya_trained_task_start | nginx-request-logging | 44 | True | 1 | 1 |  |  | 63.0835294 | 7 | 1 | 1 |  | 0.00909495 | 16.67645369 | 15 |
| 20261210-v9-rq3-seed44 | laya_trained_subtask | laya_trained_task_start | openssl-selfsigned-cert | 44 | True | 1 | 1 |  |  | 39.49704337 | 4 | 1 | 1 |  | 0.01845225 | 15.11150033 | 21 |
| 20261210-v9-rq3-seed44 | laya_trained_subtask | laya_trained_task_start | regex-log | 44 | True | 1 | 1 |  |  | 27.58717844 | 21 | 1 | 1 |  |  | 25.86382322 | 29 |
| 20261210-v9-rq3-seed44 | kev_trained_subtask | kev_trained_task_start | nginx-request-logging | 44 | True | 1 | 1 |  | 0.0092326 | 686.28796679 | 3 | 1 | 1 |  | 0.010266 | 302.01308004 | 3 |
| 20261210-v9-rq3-seed44 | kev_trained_subtask | kev_trained_task_start | openssl-selfsigned-cert | 44 | True | 1 | 1 |  |  | 667.36418229 | 3 | 1 | 1 |  | 0.0090666 | 296.05835338 | 3 |
| 20261210-v9-rq3-seed44 | kev_trained_subtask | kev_trained_task_start | regex-log | 44 | True | 1 | 1 |  |  | 485.15992941 | 9 | 1 | 1 |  |  | 487.72251605 | 9 |

## 运行

`PYTHONPATH=our-project/code/src python3 -m modelrouter.benchmark.research_results --root . --task-metadata our-project/results/benchmarks/rq5_task_metadata.json`

source_record 为 CSV 数据记录序号，source_comparison_record 为原 JSON 数组序号；合并行的全部原比较出处见 source_references。
