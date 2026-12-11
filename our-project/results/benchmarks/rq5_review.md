# RQ5 官方任务属性与同题收益

类别和难度取原Terminal-Bench 2.0 task.toml；任务规模按执行前指令字符数、原任务时限、声明CPU数和内存分别分层。时限和资源量取各批保存的官方任务配置。

评分、费用分别采用原对照的有效同题同Seed集合与费用齐全子集；费用累计全部尝试。

all含已有训练/选参暴露位置；independent只含原表标记独立于训练和选参的双方位置。

跨Seed结果只采用同题、同策略、同权重路径和同官方版本的独立任务；各Seed的全部来源逐项保留。

## 来源

| run_id | positions | ended | running | not_started | unavailable | valid_reward_1 | valid_reward_0 | missing_reward | per_episode_mtime |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-model-only | 2136 | 2136 | 0 | 0 | 0 | 749 | 598 | 789 | 2026-12-11T04:08:02+08:00 |
| 20261112-v9-joint-paired | 957 | 957 | 0 | 0 | 0 | 297 | 207 | 453 | 2026-12-11T04:00:30+08:00 |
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

## 任务规模

| field | minimum | maximum | observed_values |
| --- | --- | --- | --- |
| instruction_characters | 123 | 4346 | 86 |
| agent_timeout_sec | 600 | 12000 | 9 |
| environment_cpus | 1 | 4 | 3 |
| environment_memory | 2G | 8G | 3 |

## 跨Seed同题方向

共212个任务策略组；方向分布：DIRECTION_INCONSISTENT=9、NO_REFERENCE_GAIN=12、QUALITY_NONDECREASING_REFERENCE_COST_LOWER=12、REFERENCE_COST_UNKNOWN=179。

以下各组在所有观察Seed与来源中均未降低质量且全部尝试参考费用更低。

| baseline | router | task_id | seeds | category | difficulty | instruction_characters |
| --- | --- | --- | --- | --- | --- | --- |
| luna_high | kev_original_off | extract-elf | [42, 43] | file-operations | medium | 680 |
| terra_high | kev_original_off | configure-git-webserver | [42, 43] | system-administration | hard | 451 |
| terra_high | kev_original_off | extract-elf | [42, 43] | file-operations | medium | 680 |
| terra_high | kev_original_off | headless-terminal | [42, 43] | software-engineering | medium | 755 |
| terra_high | kev_original_off | kv-store-grpc | [42, 43] | software-engineering | medium | 1124 |
| terra_high | kev_original_off | make-doom-for-mips | [42, 43] | software-engineering | hard | 501 |
| terra_high | kev_original_off | multi-source-data-merger | [42, 43] | data-processing | medium | 1912 |
| terra_high | kev_original_off | pytorch-model-recovery | [42, 43] | model-training | medium | 1379 |
| terra_high | kev_original_off | raman-fitting | [42, 43] | scientific-computing | medium | 549 |
| terra_high | kev_original_on | kv-store-grpc | [42, 43] | software-engineering | medium | 1124 |
| terra_high | kev_original_on | raman-fitting | [42, 43] | scientific-computing | medium | 549 |
| terra_high | laya_original_off | modernize-scientific-stack | [42, 43] | scientific-computing | medium | 1188 |

指令长度为这些任务的执行前观察值；连续长度阈值与完整现金收益字段仍为空。逐Seed胜负和费用见rq5_data.json，来源组索引见rq5_cross_seed_replication.csv。

## Terra High与训练Kev OFF：独立任务类别

| source_run_id | baseline | router | workload_field | workload | subset | scored_pairs | baseline_passed | router_passed | reference_known_pairs | baseline_passed_reference_known | router_passed_reference_known | baseline_reference_usd | router_reference_usd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | data-processing | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.074663 | 0.0139704 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | security | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.0201214 | 0.0154708 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | data-processing | independent | 3 | 3 | 3 | 3 | 3 | 3 | 0.1012316 | 0.1335988 |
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
| 20261112-v9-joint-paired | terra_high | kev_trained_off | category | security | independent | 6 | 5 | 4 | 1 | 1 | 1 | 0.0666178 | 0.0383394 |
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

## 策略与任务属性的交互

同批次、同固定策略和同Router的独立任务中，共12840组类别、难度或已知子任务结构之间的描述性对照。成功率交互为两层各自Router减固定策略的成功率差之差；费用交互采用各层费用齐全配对的每对参考费用差。

逐层样本数、同题Seed集合和交互数值见rq5_policy_workload_interactions.csv；分层沿原官方属性。

## 原任务子任务结构

仅使用RQ3已逐项读取的官方任务要求；0表示已读取且没有内部子任务，其余未读取任务保持未知。下表沿用Terra High与训练Kev OFF，其余策略见rq5_workload_comparisons.csv。

| source_run_id | baseline | router | workload_field | workload | subset | scored_pairs | baseline_passed | router_passed | reference_known_pairs | baseline_passed_reference_known | router_passed_reference_known | baseline_reference_usd | router_reference_usd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | official_subtask_targets | 0 | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.074663 | 0.0139704 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | official_subtask_targets | 6 | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.0201214 | 0.0154708 |
| 20261112-v9-joint-paired | terra_high | kev_trained_off | official_subtask_targets | 7 | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.057084 | 0.019983 |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | official_subtask_targets | 0 | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261108-v9-rq1-glm | terra_high | kev_trained_off | official_subtask_targets | 6 | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261111-v9-joint-followup | terra_high | kev_trained_off | official_subtask_targets | 0 | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.074663 | 0.0139704 |
| 20261111-v9-joint-followup | terra_high | kev_trained_off | official_subtask_targets | 6 | independent | 1 | 1 | 1 | 1 | 1 | 1 | 0.0201214 | 0.0154708 |
| 20261210-v9-rq2-rq4-followup | terra_high | kev_trained_off | official_subtask_targets | 0 | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |
| 20261210-v9-rq2-rq4-followup | terra_high | kev_trained_off | official_subtask_targets | 6 | independent | 1 | 1 | 1 | 0 | 0 | 0 |  |  |

全部固定模型与Router的类别、难度及四种规模对照见rq5_workload_comparisons.csv；同题集合见JSON，原比较序号对应双方Trial和费用子集。

成功率差的95%区间采用配对胜/负概率的Bonferroni Wilson区间；不按事后轨迹生成类别或边界。

