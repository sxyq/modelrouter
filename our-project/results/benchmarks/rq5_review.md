# RQ5 官方任务属性与同题收益

类别和难度取原Terminal-Bench 2.0 task.toml；任务规模取执行前 instruction.md 的字符数，按原长度分层。

评分、费用分别采用原对照的有效同题同Seed集合与费用齐全子集；费用累计全部尝试。

all含已有训练/选参暴露位置；independent只含原表标记独立于训练和选参的双方位置。

完整现金费用、真实子任务边界的收益分层及稳定适用边界仍缺实测字段。

## 来源

| run_id | positions | ended | running | not_started | unavailable | valid_reward_1 | valid_reward_0 | missing_reward | per_episode_mtime |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 2136 | 2136 | 0 | 0 | 0 | 740 | 598 | 798 | 2026-12-08T06:20:29.091753+08:00 |
| 20261112-v9-joint-paired | 957 | 957 | 0 | 0 | 0 | 296 | 207 | 454 | 2026-12-08T06:20:29.033339+08:00 |
| 20261108-v9-rq1-glm | 1513 | 1513 | 0 | 0 | 0 | 512 | 545 | 456 | 2026-12-08T06:20:28.899847+08:00 |
| 20261111-v9-joint-followup | 54 | 54 | 0 | 0 | 0 | 46 | 5 | 3 | 2026-12-05T08:32:45.649071+08:00 |
| 20261206-v9-rq3-subtask | 8 | 8 | 0 | 0 | 0 | 8 | 0 | 0 | 2026-12-10T07:13:28+08:00 |
| 20261206-v9-rq3-subtask-kev-cpu | 8 | 4 | 0 | 4 | 0 | 4 | 0 | 0 | 2026-12-07T04:25:12+08:00 |
| 20261207-v9-rq4-effort-only | 8 | 8 | 0 | 0 | 0 | 4 | 0 | 4 | 2026-12-07T16:10:25+08:00 |
| 20261207-v9-rq4-effort-only-kev-cpu | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 2026-12-07T17:28:25+08:00 |
| 20261207-v9-rq4-effort-only-kev-cpu-vm | 4 | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 2026-12-07T21:38:06.490460+08:00 |
| 20261207-v9-rq4-info-only | 12 | 12 | 0 | 0 | 0 | 11 | 1 | 0 | 2026-12-09T03:42:32+08:00 |
| 20261210-v9-rq2-rq4-followup | 40 | 40 | 0 | 0 | 0 | 37 | 1 | 2 | 2026-12-10T12:58:19+08:00 |
| 20261210-v9-rq4-teacher-summary | 8 | 8 | 0 | 0 | 0 | 8 | 0 | 0 | 2026-12-10T10:31:56+08:00 |

## Terra High与训练Kev OFF：独立任务类别

| source_run_id | baseline | router | workload_field | workload | subset | scored_pairs | baseline_passed | router_passed | reference_known_pairs | baseline_passed_reference_known | router_passed_reference_known | baseline_reference_usd | router_reference_usd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | data-processing | independent | 4 | 4 | 4 | 4 | 4 | 4 | 0.1758946 | 0.1475692 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | data-querying | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.0363956 | 0.03640512 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | data-science | independent | 5 | 4 | 4 | 1 | 1 | 1 | 0.1537654 | 0.11638155 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | debugging | independent | 3 | 3 | 3 | 3 | 3 | 3 | 0.2403804 | 0.1597942 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | file-operations | independent | 4 | 2 | 1 | 4 | 2 | 1 | 0.2264548 | 0.2230624 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | games | independent | 1 | 0 | 1 | 1 | 0 | 1 | 0.0581814 | 0.0389792 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | machine-learning | independent | 2 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | mathematics | independent | 4 | 4 | 3 | 1 | 1 | 1 | 0.0549334 | 0.0762999 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | model-training | independent | 2 | 2 | 2 | 1 | 1 | 1 | 0.0185698 | 0.0419222 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | optimization | independent | 1 | 0 | 1 | 0 | 0 | 0 |  |  |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | personal-assistant | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | scientific-computing | independent | 8 | 4 | 4 | 6 | 3 | 2 | 0.356536 | 0.35298191 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | security | independent | 7 | 6 | 5 | 2 | 2 | 2 | 0.0867392 | 0.0538102 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | software-engineering | independent | 24 | 21 | 20 | 12 | 11 | 11 | 1.2307428 | 0.6845843 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | system-administration | independent | 9 | 6 | 5 | 5 | 3 | 3 | 0.3651648 | 0.3621424 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | video-processing | independent | 1 | 0 | 0 | 0 | 0 | 0 |  |  |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | data-processing | independent | 3 | 3 | 3 | 1 | 1 | 1 | 0.020213 | 0.0645606 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | data-science | independent | 3 | 1 | 1 | 2 | 1 | 1 | 0.2049744 | 0.381234 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | debugging | independent | 2 | 2 | 2 | 0 | 0 | 0 |  |  |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | games | independent | 1 | 1 | 0 | 1 | 1 | 0 | 0.0236952 | 0.0239774 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | machine-learning | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | mathematics | independent | 2 | 2 | 2 | 1 | 1 | 1 | 0.0158066 | 0.114096 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | model-training | independent | 2 | 2 | 2 | 2 | 2 | 2 | 0.19164 | 0.1522974 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | personal-assistant | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | scientific-computing | independent | 4 | 1 | 2 | 2 | 0 | 2 | 0.0409002 | 0.2783076 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | security | independent | 5 | 4 | 4 | 2 | 2 | 2 | 0.0545444 | 0.1328106 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | software-engineering | independent | 9 | 7 | 8 | 2 | 2 | 2 | 0.0385912 | 0.1647586 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | category | system-administration | independent | 2 | 1 | 1 | 1 | 0 | 0 | 0.288662 | 0.5383532 |
| 20261111-v9-joint-followup | terra_high | kev_trained_off | category | data-processing | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.074663 | 0.0139704 |
| 20261111-v9-joint-followup | terra_high | kev_trained_off | category | security | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.0201214 | 0.0154708 |
| 20261210-v9-rq2-rq4-followup | terra_high | kev_trained_off | category | data-processing | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261210-v9-rq2-rq4-followup | terra_high | kev_trained_off | category | security | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |

全部固定模型与Router的类别、难度、指令长度对照见rq5_workload_comparisons.csv；同题集合见JSON，原比较序号对应双方Trial和费用子集。

成功率差的95%区间采用配对胜/负概率的Bonferroni Wilson区间；不按事后轨迹生成类别或边界。

