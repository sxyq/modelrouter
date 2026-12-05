# ModelRouter

ModelRouter 研究长程 **单 Agent** 执行中的模型与 Provider 原生推理档位联合路由，并以真实任务成功率和完整执行成本评价阶段、实际子任务边界及生成决策粒度。当前方法与结果入口见 [研究总纲](our-project/planning/RESEARCH_OVERVIEW.md)、[项目现状](our-project/planning/PROJECT_STATUS.md) 和 [实验决策记录](our-project/planning/EXPERIMENT_QA.md)。旧目录迁移和双子代理计划仅为历史资料。

ModelRouter 是面向长程 Agent 任务的模型、推理档位与成本研究项目。

## 统一文献入口

文献唯一根目录位于 Project-Code-Generation v2；线上管理规则固定到 [v2 commit 3eb3730d32](https://github.com/sxyq/Project-Code-Generation/tree/3eb3730d32dbeadbbc8541a41d8a94af9c1338e9/论文与汇报/参考文献)，正式记录使用 `library_id` 与 `version_id`。本仓库通过 `python3 scripts/literature.py L0038 v01` 解析共享 PDF；本机可设置 `LITERATURE_ROOT`，未设置时从共同父目录发现 v2 根。历史 PDF、Manifest 与笔记仍在迁移，不作为第二套现行库；独有方法论述和实现血统保留至证据迁入完成。
新增 L0117/v01（Paper2Code，80/A），证据与统一索引见 [Project-Code-Generation v2 内容提交 ec896622](https://github.com/sxyq/Project-Code-Generation/tree/ec896622289664d96b08ae02ef1171c70e7bb7b6/论文与汇报/参考文献)。
新增 L0118/v01（RepoClassBench，69/B），证据与统一索引见 [Project-Code-Generation v2 内容提交 55d7fee](https://github.com/sxyq/Project-Code-Generation/tree/55d7feea499c83b4dd57a2391928b267cdce23ba/论文与汇报/参考文献)。
新增 L0119/v01（软件工程综述，58/B），证据与统一索引见 [Project-Code-Generation v2 内容提交 1c9614e](https://github.com/sxyq/Project-Code-Generation/tree/1c9614e6f29fc111b843bcc3a8c36cb575c4207a/论文与汇报/参考文献)。
新增 L0120/v01（CIAO，73/A），证据与统一索引见 [Project-Code-Generation v2 内容提交 72ad338](https://github.com/sxyq/Project-Code-Generation/tree/72ad338ad03674d7b50d49e4db9b9c1d10b20e7b/论文与汇报/参考文献)。
新增 L0121/v01（RAD-AI，62/B），证据与统一索引见 [Project-Code-Generation v2 内容提交 65b5ce9](https://github.com/sxyq/Project-Code-Generation/tree/65b5ce9cc41cc050a36bde504bf9947625edb668/论文与汇报/参考文献)。
新增 L0122/v01（Generating Software Architecture Description from Source Code using Reverse Engineering and Large Language Model，63/B），证据与统一索引见 [Project-Code-Generation v2 内容提交 69e470b](https://github.com/sxyq/Project-Code-Generation/tree/69e470b3750ec19bc11630a8a4cf12dc3c778a45/论文与汇报/参考文献)。
新增 L0123/v01（Using LLMs to Evaluate Architecture Documents: Results from a Digital Marketplace Environment，72/A），证据与统一索引见 [Project-Code-Generation v2 内容提交 af5dfd1](https://github.com/sxyq/Project-Code-Generation/tree/af5dfd122801a72a90bf0c804879a8e039c61eb0/论文与汇报/参考文献)。
新增 L0124/v01（The ARDoCo Tool Landscape: REST API, TraceView, and TraceViz for Architecture Traceability，55/B），证据与统一索引见 [Project-Code-Generation v2 内容提交 3eb3730](https://github.com/sxyq/Project-Code-Generation/tree/3eb3730d32dbeadbbc8541a41d8a94af9c1338e9/论文与汇报/参考文献)。

新增 L0117/v01（Paper2Code，80/A），证据与统一索引见 [Project-Code-Generation v2 内容提交 ec896622](https://github.com/sxyq/Project-Code-Generation/tree/ec896622289664d96b08ae02ef1171c70e7bb7b6/论文与汇报/参考文献)。

**当前进度与正式结果**见[Benchmark 汇总](our-project/results/benchmark/README.md)及[原队列接续](our-project/results/iterations/20261107-v9-full-method/next_execution.md)。[RQ2](our-project/results/benchmarks/rq2_review.md)、[RQ3](our-project/results/benchmark/rq3/review.md)、[RQ4](our-project/results/benchmarks/rq4_review.md)、[RQ5](our-project/results/benchmarks/rq5_review.md)复用四批真实记录。下方数字保留2026-11-30历史快照。

**历史现场读数（2026-11-30 09:00:22 +08）**：Joint 控制器 PID `3864741`、凭据持有 PID `3864736` 已自然退出；ModelRouter 服务 PID `327621` 与状态页 PID `832433` 保持运行，`17898` 已关闭。A6000 为 1,588／49,140 MiB、0%、25°C、10.03 W。

**正式恢复记录**：`filter-js-from-html/laya_trained_on` Trial `77059358-05e6-4f00-b8c9-312252a08a90`为有效官方Reward0，原生断言实际执行；GLM原生用量为输入3591、缓存2560、输出3330、参考费$0.00189645，Terra为输入40354、缓存20736、输出2778、参考费$0.03454480，已知生成参考费小计$0.03644125。该Trial原生总体`usage`、`actual_billed_cost`仍为`null`，`cost_statuses`含`UNKNOWN`，小计不作为总成本。`kev_original_off/on`两条HTTP401均发生在生成器首轮`gpt-6-luna`，不是Terra或GLM，归类`NON_RECOVERABLE`，Trial分别为`8fe13cef...`与`f89ed1f5...`，不归因EOF。旧技术故障Reward0、四个`code-from-image` Laya的`PROVIDER_RESPONSE_EOF`与原Trial关系均保留。

**账户端点恢复记录（2026-11-29 05:11:12 +08起）**：现有控制器`/proc/1154474/fd/5`与`fd/3`共用原memfd；主Agent将统一配置中既有`luna-oneapi`对象以6686字节写入该memfd，`ProviderRegistry.select_active_endpoint('luna','gpt-6-luna',('luna-colink','luna-codegoai'))`已返回`luna-oneapi`。旧`filter-js-from-html`两条Trial `8fe13cef-810a-4f9f-bf06-f7da6b87c585`与`f89ed1f5-8f80-4fbf-ae02-3b8adca318a8`分别记录`luna-colink` HTTP403 `This account only allows Codex official clients`与`luna-codegoai` HTTP401 `Invalid token`，两者属于账户可用性故障；响应保存在对应私有`provider_responses/*-0.sse`与`*-0.retry-001.sse`。后续真实`mailman`恢复中，job `mailman--laya_original_on--s42--infrastructure-recovery-2/mailman__BMvJeF5`的`laya_original_on` Seed42 Trial `b8bc7f34-2444-4722-9dd5-ecdd734b5f7f`的teacher decision `...-3`于05:17:12、generator decision `...-4`于05:18:29，均为`attempt_index=1`、`gpt-6-luna`、4096输出、`luna-oneapi` HTTP403，耗时63448.625ms／62342.955ms；job `mailman--laya_trained_off--s42--infrastructure-recovery-2/mailman__LE2seLZ`的`laya_trained_off` Seed42 Trial `85dbb31c-fb4e-4d7d-9079-4ae6456a1926`的generator decision `...-3`于05:18:32同为`attempt_index=1`、high/4096、`luna-oneapi` HTTP403，耗时62789.378ms。三条均`max_extra_retries=100`、`retry_scheduled=true`、`usage_status=MISSING`、Token与`cost_usd`为`null`；对应115字节响应均为`{"error":{"message":"openai_error","type":"bad_response_status_code","param":"","code":"bad_response_status_code"}}`。两份Harbor `result.json`的原始reward0对应`NonZeroAgentExitCodeError`与最终HTTP401，正式状态仍`NOT_EVALUATED`，不计正常断言Reward0；此前成功事件的用量和参考费继续保留。当前账户池为`luna-colink`403、`luna-oneapi`403、`luna-codegoai`401，第三端点已接入但尚不可用。现有Router最多2并发继续沿单题恢复入口运行。

**RQ1运行状态（Model-only 03:57:57；联合 08:41:57；历史 13:15:36）**：[Model-only Seed43报告](our-project/results/benchmark/rq1/terminal-bench-2.0/20261112-v9-model-only/review.md)覆盖2136个位置，2136项已结束；有效 Reward 为718/587，缺有效评分770，Verifier依赖失败61，3518个Trial，已知参考费$83.91832863，3444次请求费用未知，额外重试16391次，技术恢复1381次／1373个位置。联合957项：957项结束、0项运行、0项未开始；Reward为277/195，缺有效评分485，1138个Trial，已知参考费$28.19640873，925次请求费用未知，额外重试3365次，技术恢复181次／146个位置。历史1513项：1513项已结束、0项运行、0项未开始；Reward为504/536，缺有效评分471，Verifier依赖失败2，3590个Trial，已知参考费$76.85847594，2101次请求费用未知，额外重试7485次，技术恢复1257次／862个位置。三批逐项状态沿各自最新 `per_episode.csv` 保留。

Joint 72项为原957配置中的PENDING位置，已按原配置完成；上一轮CLI临时使用9个`--exclude-task`×8个Laya/Kev策略只解释此前未启动原因，runner观察器记录本次控制器自然退出码0。

**最新服务器正式摘要**：Model-only `2136/2136` 结束、Reward `718/587`、缺有效评分 `770`；Joint `957/957` 结束、`0` 运行、`0` 未开始、Reward `277/195`、缺有效评分 `485`；历史 `1513/1513` 结束、Reward `504/536`、缺有效评分 `471`、Verifier依赖失败 `2`。三批已知模型与教师参考费合计 `$188.97321330`，费用未知 `6470` 次，完整现金费用保持 UNKNOWN。

**历史技术恢复新增**：`vulnerable-secret/glm_high/42` Trial `022f324a-af3b-41f6-9658-e179f2a3ffe2`、`large-scale-text-editing/laya_trained_on/42` Trial `c7913f76-f99b-42d6-beba-385064d90ff4`、`large-scale-text-editing/kev_original_on/42` Trial `87375a3b-070d-4d14-a0de-78356cc39681`、`large-scale-text-editing/kev_trained_off/42` Trial `a2eab087-6f62-47ab-bb5f-5528ac3c20d9`均保留原始`official_reward=0`，公开`reward`为`null`，不计有效Reward；原Trial、后继Trial、请求费用和时长保留。

### 旧摘要（历史留存）

**当前公开摘要（Model-only正式快照2026-11-29 12:52:47 +08；联合正式导出2026-11-29 11:55:32 +08；历史正式导出2026-11-30 02:38:16 +08）**：Model-only保留2136项结束、Reward718/587、缺有效评分766、65项Verifier依赖失败、3512个Trial；联合保留957项中885结束、0运行、72未开始，Reward276/193、缺有效评分416、Trial1061。新增6条`code-from-image/Seed43`原始Trial已在逐位置结果中，其中`kev_original_off`的`f2fa2df5-d435-4400-9dc5-5836ad96bc20`与`kev_original_on`的`a9b3ecfa-885f-4f8b-8370-3669272f115c`为官方Reward1并计入当前276个Reward1，四个Laya最新Trial `7779c31-5c71-42b5-bfb2-2b30a46bf8eb`、`e6cce09b-f5b5-48c4-83ba-c2636a2557a4`、`1387eb4e-899d-49e0-b5c7-b3074d7337dc`、`07f1ee4d-6e2f-455d-8111-2ec37d0d17c5`保持`PROVIDER_RESPONSE_EOF`缺分；六条均为各位置第3条Trial，原Trial和恢复Trial保留，未重复计数。历史1513项中1511结束、2运行、0未开始，Reward504/534，缺分467，Verifier依赖失败6，Trial3568，已知模型与教师参考费合计$76.41433625，费用未知2076，额外重试7414，技术恢复1237/861；历史新增分数及逐项状态以最新 `per_episode.csv` 和公开报告为准。旧缺报告105由Model-only81、Joint1、历史23组成，`81+23=104`少了Joint的1项。Provider批次审计：Model-only 44341条、联合13808条、历史21184条，合计79333条；带index 78699条，缺index 634条，无index>100。各批GLM/Luna/Terra最大index分别为Model-only 100/100/100，联合63/49/100，历史85/63/100，RETRY_LIMIT分别11/8/6。费用只使用已知参考费，完整现金费用保持未知。

**联合 `code-from-image` Trial 对应**：`laya_original_off`原Trial `b6b6db6c...`、`33464f22...`后为`7779c31...`；`laya_original_on`原Trial `0eb0ea1a...`、`d33d7225...`后为`e6cce09b...`；`laya_trained_off`原Trial `b0223dde...`、`75db52e8...`后为`1387eb4e...`；`laya_trained_on`原Trial `ed87756b...`、`2931eace...`后为`07f1ee4d...`；`kev_original_off`原Trial `123523fa...`、`84159ee0...`后为官方1的`f2fa2df5...`；`kev_original_on`原Trial `93a0da4c...`、`6731422b...`后为官方1的`a9b3ecfa...`。四条Laya的正式`recovery_reason`字段为`PROVIDER_CAPTURE_COLLISION`，分析归类保留`PROVIDER_RESPONSE_EOF`。

**Provider部署记录**：正式源码路径为`our-project/code/src/modelrouter/providers/provider.py`，A6000路径为`/home/syy/路由/our-project/code/src/modelrouter/providers/provider.py`；当前EOF工作区改动基于HEAD `95472c8aa`，远端mtime为2026-11-29 04:12:32 +08，`query_raw`仍为初次请求加最多100次额外重试（`range(101)`、`attempt_index<100`）。三批实际尝试为Model-only 44341、联合13808、历史21184；GLM/Luna/Terra最大index分别为100/100/100、63/49/100、85/63/100，教师调用共用同一Provider、期限和100次上限；后续运行时改动与原批次源码版本分开记录。

历史本轮终局为`sanitize-git-repo/laya_trained_on`官方Reward 0、`sanitize-git-repo/kev_original_off`官方Reward 1、`torch-tensor-parallelism/laya_original_off`官方Reward 0、`torch-tensor-parallelism/laya_original_on`官方Reward 0、`torch-tensor-parallelism/kev_trained_off`官方Reward 1、`torch-tensor-parallelism/kev_trained_on`官方Reward 0、`tune-mjcf/laya_trained_off`官方Reward 1、`tune-mjcf/laya_trained_on`官方Reward 0、`caffe-cifar-10/laya_trained_off`官方Reward 0、`caffe-cifar-10/laya_trained_on`官方Reward 0、`caffe-cifar-10/kev_trained_on`官方Reward 0、`code-from-image/laya_original_off`官方Reward 0；各Trial、首次连接拒绝、HTTP 502、AgentTimeout及官方产物均保留。`tune-mjcf/laya_trained_off`初始等待GPU 898.777秒、任务资源2G，`laya_trained_on`初始等待GPU 746.665秒、任务资源2G；两项 caffe 恢复各为资源2G、最终均为官方Reward 0。`caffe-cifar-10/kev_trained_on`与`code-from-image/laya_original_off`最终均为官方Reward 0，保留三次恢复Trial与原始连接拒绝、HTTP 502、AgentTimeout记录。`per_episode`另保留`raman-fitting/glm_low`的运行记录。`sparql-university/laya_original_off`取得GLM Low官方0，`laya_original_on`取得Terra High官方1。联合72项只来自既定排除题×8个Laya/Kev策略，`code-from-image`不在排除范围。`code-from-image`其他Laya项仍为Provider技术缺分，NOT_EVALUATED不计为0。

质量与成本（正式比较）：历史固定`terra_high`与`rule_sticky`同题有效80对，通过50/57；费用齐全44对，通过28/31，参考费$5.4933694/$3.10237532。联合`terra_high`与`kev_trained_off`有效69对，通过52/50；费用齐全41对，通过32/31，参考费$3.0037582/$2.29393258。Model-only High trainedKev OFF/ON有效71对，通过52/53；费用齐全18对，通过14/16，参考费$1.1053629/$0.8721172；原始OFF High与训练OFF High有效50对，通过24/37，费用齐全18对，通过11/13，参考费$0.15584306/$1.2632152。Model-only原生档位同题配对为8个family/version/teacher基名的24条Low/High/Max比较：Low–High有效404对、通过189/248；Low–Max356对、通过179/218；High–Max358对、通过232/220。费用齐全配对分别为154/102/102对，通过95/109、62/75、75/77；参考费分别为Low/High $3.89353958/$5.50054729、Low/Max $2.59657662/$7.44889006、High/Max $3.57641836/$7.73872803；完整现金费用保持未知。Model-only comparisons实际272条、Joint291条，共同224条；联合主批87题加followup两题共89题Seed43来源。`kev_trained_off`对`kev_trained_off_model_only_high`为63对、通过46/43，费用齐全32对、通过26/21，参考费$1.955791455/$2.9799725；`kev_trained_on`对`kev_trained_on_model_only_high`为58对、通过39/44，费用齐全7对、通过7/7，参考费$0.32928409/$0.2673698。总体策略统计继续保留`terra_high`52/83与`rule_sticky`59/83。

## 项目目录分类

| 职责 | 当前目录 | 主要入口与内容 |
|---|---|---|
| 正式源码 | `our-project/code/src/modelrouter/` | [包职责](our-project/code/README.md)：Harbor适配、状态、Provider、联合路由、AA、教师、训练与Serving |
| 当前自有测试 | `our-project/code/tests/` | 按正式模块分类；原`router_data/`七文件归入training/telemetry，旧Pilot文件归入operations/legacy |
| 保留的命令入口 | `router_data/`、`scripts/`、根目录Python入口 | 复用已有包及训练路径；[脚本分类](scripts/README.md)，历史脚本单列 |
| 科研规划 | `our-project/planning/` | 四份现行核心规划，旧方案按日期保留 |
| 数据与来源 | `our-project/data/`、`data/` | [数据总入口](our-project/data/README.md)：公开来源、自有调用、训练材料、用途；大型全量保留A6000原位置 |
| 完整任务结果 | `our-project/results/benchmark/rq1/terminal-bench-2.0/`、`our-project/results/iterations/` | 正式2.0 RQ1唯一批次；[75历史批次索引](our-project/results/README.md#全项目迭代目录索引)保留原Harbor/Verifier |
| 任务覆盖与历史图表 | `our-project/results/benchmark/`、`benchmarks/` | [89题进度、Pass率与费用](our-project/results/benchmark/README.md)；预填图表列为历史 |
| 训练结果与参数 | `our-project/results/training/`、`runs/`、A6000 `models/` | [版本与训练](our-project/results/training/training_research.md)；原始、新池、旧参考、Serving及F15恢复分别保留 |
| 实验配置 | `our-project/experiments/`、`experiments/` | 现行模型/协议配置、原实验参数；私人用量与凭据不公开 |
| 文献与外部参考 | `our-project/literature/`、`our-project/external/`、`research/`、`papers/`、`external-projects/` | 论文、笔记、来源登记、历史研究；根`external/`保存本机上游仓库，不纳入Git |
| 汇报与展示 | `汇报/`、`our-project/汇报/`、`our-project/dashboard/`、`docs/training-dashboard/` | 论文图表方案、组会资料和已有看板；展示数值按原来源解释 |
| 历史运行资料 | `our-project/docs/`、`docs/` | 日期化报告及[旧Docker资料](our-project/docs/operations/legacy/HARBOR_DOCKER_STATUS_20261018.md)，不作当前执行指令 |
| 本地运行与生成产物 | `.runtime/`、`our-project/.runtime/`、`.tmp/`、`output/`、Python缓存 | 环境、私有请求与生成文件，保留本地；`.git/`及旧`.workbuddy/`资料保持原位置 |

**数据来源与 Provider 政策台账**：[DATA_SOURCE_AND_POLICY_REGISTRY.md](our-project/data/DATA_SOURCE_AND_POLICY_REGISTRY.md)：公开轨迹、模型比较、缓存、时间/预算与 Provider 来源状态。台账是来源登记，不代表已有原生档位实测分数或新实验结果。

**全项目数据与成果**：[数据总入口](our-project/data/README.md)列出已探索来源、取得的数据、训练材料和用途；[模型版本与训练进度](our-project/results/training/training_research.md)区分原始版、新GLM研究版、旧固定Val参考、Serving和F15恢复。当前两新池代表各17更新已完成，原38组25完成，F15保存61180步，19:10台北取样无训练进程。

**完整任务成果**：[89题清单与费用](our-project/results/benchmark/README.md)：Agent尝试29题，22题有官方Reward，7题尝试但无Reward，60题尚无Agent运行；神经Router参与25题。当前GLM池三题中Laya原始/训练通过2/3、1/3，Kev两版各1通过/1失败/1缺Reward。模型+教师已知参考费分别$0.13532442/$0.11108159、$0.03250188/$0.17776966，除原始Kev外均有请求费用缺失；全部实收及资源价未知。[75批次](our-project/results/README.md#全项目迭代目录索引)的198记录保留旧池、映射和Oracle身份。

原始服务器日志、凭据、浏览器调试文件和外部仓库源码不纳入本仓库。

## 外部文本模型配置

当前联合候选为 GPT-6 Luna、GLM-5.3-Flash 与 GPT-6.1 Terra。精确 `model_id`、Provider、协议、原生 Effort 菜单和当前可用条件按 Registry 与实际 Provider 能力记录，不假设不同模型支持相同档位，也不将旧 HY4 结果改写为 GLM 结果。

GLM沿唯一私人配置绑定Colink，精确请求与返回为`glm-5.3-flash`。Low/High/Max均已有实际工具及原Harbor官方Reward 1，返回Effort未报告；旧High额度耗尽、429与空流保持。49次最新尝试已结束，33有效终局/21个1/12个0，16无Reward；训练收益及完整现金净收益仍缺。

候选动作是实际支持的 `(model, native_effort)` 组合；请求与返回身份、档位分别记录，未知保持未知。15 个联合候选是本轮规划目标，实际每批动作集合按 Provider 支持、工具与上下文条件生成；不支持或未证实的组合不补齐成可运行候选。

AA 能力证据按精确模型和原生档位保存实际测量、版本、来源和时间；没有同档测量的字段保持 `NOT_MEASURED`，不复制模型级分数。TTL、强制刷新、STALE及同批固定 `snapshot_id` 已实现，路由决策不逐次联网。v7共有130项真实指标，Luna/Terra各六档、GLM仅Max；GLM Low/High、授权API完整数据、模型revision和官方发布时间仍缺。

ModelRouter与Code Generation统一读取本机 `~/.agent-global/外部文本模型.local.json`。URL、Key、供应商池及模型账户绑定仅在此文件维护；`EXTERNAL_TEXT_MODEL_CONFIG`只指定文件位置。账户统一列在 `providers`，各组默认账户在 `defaults`，ModelRouter模型账户绑定在 `account_endpoints`，并发及输出等运行参数在 `provider_settings`。

旧项目凭据JSON、env和示例已删除。实验JSON只保留模型、协议、预算、费率及Router地址。统一文件为私人文件，不提交Git；后续接入也使用同一来源，现有进程在下一次正常启动时加载，不为迁移重启健康任务。此范围不包含图像、视频或客户端登录凭据。

实验直接请求选中的精确模型 ID，生成和教师调用均不替换为其他模型。同模型账户切换不改变模型身份；旧映射调用仅保留历史数据。正式 Agent Benchmark 只使用 Harbor `DefaultAgent` 与原 Evaluator；本地 development 命令、`sandbox/canary_verifier.py` 和 `experiments/harbor` 同名 shim 已删除。旧 Mock `pwd`/`fix-git` 分数仅作历史记录，不是可运行或推荐的 smoke 入口。

## 当前研究与跨对话恢复入口

**当前研究入口**（以共享工作树中的现行文件为准）：

1. **[PROJECT_STATUS.md · 唯一实时状态源](our-project/planning/PROJECT_STATUS.md)**：当前阶段、任务、授权、阻塞及唯一下一行动。
2. **[EXPERIMENT_QA.md · 问答批准记录](our-project/planning/EXPERIMENT_QA.md)**：实验 Q-ID、用户明确确认的决策、未答事项及影响。
3. **[RESEARCH_OVERVIEW.md · 研究方法与证据](our-project/planning/RESEARCH_OVERVIEW.md)**：五个 RQ、单 Agent 方法、评测和证据范围。
4. **[汇报三 · 论文实验与图表规划](汇报/汇报三/ModelRouter论文实验与图表规划.md)**：Fig.1–8、Table 1–12 及各结果位置。

**状态顺序**：项目现状 → 决策记录 → 研究总纲 → 论文图表规划。历史协作草案不覆盖当前方法。

旧 `our-project/planning/IMPLEMENTATION_RESEARCH.md` 与 `our-project/literature/report.md` 仅是历史参考，不代表现在唯一实现方案。坚持一个研究主线，不因开启新聊天而新建重复工程链。

2026-10-19 双子代理长周期文档保留为历史计划，不是当前协作或研究方法。

## 论文实验方案专题与汇报资料

现有**数据来源台账 + 上述四份正式规划文档**保持原有职责与新对话必读顺序。下面的资料排在这些入口之后，主要用于论文实验设计和组会展示，**不是新的实验状态源**：

- **[汇报三 · 论文实验方案专题](汇报/汇报三/README.md)**：V9 五个 RQ、8 图和 12 表；RQ3 研究单 Agent 阶段、真实子任务边界与生成决策粒度，阶段识别不等于任务拆分。
- **[全部汇报目录](汇报/README.md)**：汇报一、汇报二、汇报三的主题与入口。

**提醒**：实验方案内的结果数值单元格有意留空，不以预测值或空白的“0”代替未运行的实验。

## 跨仓库开题答辩与对话交接

统一入口：[独立对话交接分支](https://github.com/sxyq/Project-Code-Generation/tree/docs/dialogue-handoff)。答辩涉及代码生成与模型路由；本仓库继续以 PROJECT_STATUS、EXPERIMENT_QA、RESEARCH_OVERVIEW 和正式结果为权威，不复制跨仓库台账。每项独立任务结束前按[交接维护规范](https://github.com/sxyq/Project-Code-Generation/blob/docs/dialogue-handoff/对话交接/06_交接维护规范.md)检查并必要更新、精简和验证交接，交接仅提交至 Project-Code-Generation/docs/dialogue-handoff，不改变本仓库原有实验管理规则。
