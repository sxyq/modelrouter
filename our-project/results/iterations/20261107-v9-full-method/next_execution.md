# 下一批完整关联 Execution 工作包

## 本轮执行范围

**2026-12-11 12:49台北接续。** 16批4,806个计划位置均已实际尝试；S1/S2/S3新增十二次训练及26个官方位置已结束，结果沿[研究总纲](../../../planning/RESEARCH_OVERVIEW.md)。M的raman-fitting新增有效0；J的cancel-async-tasks最新Trial因GLM-Colink持续502记PROVIDER_RETRY_DEADLINE，原始0保留、有效评分空。两位置CLI共耗时3,081.0109秒、CPU706.0758秒、最大RSS9,370,333,184字节、退出0；该退出状态表示控制器完成，评分按各Trial列示。

`openssl-selfsigned-cert--laya_original_off_model_only_max--s43`已取得官方1（Trial `4e985198-d9f6-488a-9aac-5da069abcd85`），控制PID2248064退出0，完整导出与公开产物已同步；SSH中断使本次任务资源统计未知。精确模型ID保持`glm-5.3-flash`，统一私人配置默认账号切至已有`glm-colink-deepseek-account`后实际执行成功。

后续12位置串行命令在Scheduler启动阶段返回`GPU admission paused by dedicated model mode`，尚未产生Trial。只读状态为H3 Ref2VA专用模式`loading`、时长900秒；CUDA四个overfull-hbox和八个cancel-async-tasks位置保留待执行。现在沿原CPU链恢复`vulnerable-secret--glm_high--s42`。早期`20261207-v9-rq4-effort-only-kev-cpu`四位置因Docker未启动未产生Trial；对应`-cpu-vm`四位置已有有效官方1。控制器读取Resume后的实际Job改动已部署；源码与监督导出提交`df5371104c`已推送。已有有效0/1保留；后续缺分依实际故障和已恢复条件逐题接续。

**2026-12-06 M51最终回执（+08）。** `train-fasttext/43`的Laya原始ON Low／High两项均结束，Trial分别为`600a50a4-b3d1-4428-98e6-60a50a7cd4c0`（`PROVIDER_REQUEST_FAILED`）与`93f0d5e7-6baf-4aa8-8c77-eb357bf0c932`（`VERIFIER_REPORT_ABSENT`），Reward均空、单元退出码2；原CLI及task-resources退出0。M共3739 Trial、740／598有效Reward、798缺分。4个`git-leak-recovery`缺分位置以401／403 `NON_RECOVERABLE`结束；另2项已有有效官方0／1，不重跑。历史`raman-fitting/glm_low/42`与`dna-insert/glm_low/42`旧`RUNNING`事件对应已结束的有效官方0，原始事件保留。

12-04 22:41历史缓存的1753个缺分位置：`technical_fault`无标记1432、Provider重试到期139、Verifier报告缺失107、首生成前超时31、Router决策超时16、请求失败16、输出额度超限12。末Trial最后非空HTTP为200共571、401共201、403共33、其他88、未记录860。此为当时筛选来源，后续缺分数沿新包；认证失败保留原身份，已有有效0／1直接跳过。

历史原56候选中，首22、固定5、原27移出固定5后实选22的`selected_units`按任务／策略／Seed并集49，三组交集0，本轮尝试均已结束；余7项为原包确认的4个`invalid_prompt`与3个`complexity=low`不支持，保留原请求错误，不按未改请求机械重试。18项旧`.fp.raw`的`AttributeError`留在历史尝试，04:48:12正式review末Trial该类为0。

**2026-12-06研究汇总。** `research_results.py`已在A6000按四批4660个Episode位置重析并同步本机：[RQ2](../../benchmarks/rq2_review.md)、[RQ3](../../benchmark/rq3/review.md)、[RQ4](../../benchmarks/rq4_review.md)、[RQ5](../../benchmarks/rq5_review.md)。M源为3739 Trial、`per_episode_mtime=2026-12-06T16:21:18.713531+08:00`；RQ2–RQ5 review于16:27:19 +08生成，状态均为`PARTIAL_RECORDED_RESULTS`。比较保留各自来源及评分／费用齐全分母。RQ2固定K=3，15项登记动作中14项有请求；RQ3现有两题未发现可追溯的原任务子任务边界，真实边界及配对结果仍缺。

12-05 13:51历史重析中，RQ5类别／难度分层表7492→6318行：既有相同比较合并减少1230个重复分层行，分层更新新增56行；该数量按分层记录计，实验数量沿四批原Trial记录。89个任务的属性继续沿原官方元数据；Joint独立软件工程层Terra High→训练Kev OFF仍24个评分对、21→20个通过，费用齐全12对、双方各11个通过。真实子任务来源及S1／S2／S3独立监督结果仍缺，未知成本保持空值。下列跨方法摘要仍取M 11:29:22，J内部取12:48:05。

**2026-12-04组末历史回执（+08）。** 原61个唯一位置的该轮恢复尝试均已结束：M42为有效1／0各14／3、HTTP401缺分25；J19为有效1／0各1／2、HTTP401缺分15及403缺分1。合计有效15／5、401缺分40、403缺分1。qemu High保留原Verifier 1及有效Reward null，Max取得有效1；原始错误、全部Trial与消费继续保存。M12、J5及qemu2当时已结束，后续同位置沿新CSV更新，不把该表当当前剩余清单。

批次入口及原生推理文件锁已移除；`2c9a5025c`于07:42:51部署读回一致，`be514ccf9`已推送并于10:57:27部署`checkpoint.py`读回一致，删除route的两行`gpu_lock_path`迁移载荷。保留实际显存、原任务deadline及原推理精度；J未因部署重启，随后自然退出。sam原筛选`119126e7b`于08:36:37远端读回一致，返回`ROUTER_RUNTIME_VERSION_MISMATCH`。项目并行规则已随`93e5a51ca`推送。09:15的GPU空闲1467 MiB、Comfy运行1项及Blender计算为历史现场读数，与下表正式统计分别保存。

`6e8ac4e26`已提交推送，将`MODELROUTER_DOCKER_GC=off`经原CLI载荷与环境传至远端；11:57的`.runtime/docker-lifecycle/gc.lock`等待保留为恢复前历史。`bee33c417`将取消后读取空Agent轨迹的JSON错误沿用`ROUTER_BEFORE_GENERATION_TIMEOUT`；旧`94cae6fd`的GPU等待、`AGENT_CANCELLED`及原错误继续保存，官方0／1保持。后续原CLI自带`17898`完整生命周期，Router并发2、无GPU文件锁、GC off。

J19原件已齐全：从265,341,464字节原`.private.tar.zst`找回19份`resume_state.json`、19份`official_trials.jsonl`及19个`jobs/`目录，共57／57；21个真实旧Trial的`result.json`齐全、ID一致。归档复查新增文件0；03:56回执确认当前位置均有`official_trials.jsonl`／`jobs/`。12-03的`1216211`／`1216216`选中0并退出及公开暂存目录记录保留为恢复前历史。

12-03接续历史：精确入口`06a821368`于15:07 A6000两源码部署读回一致，支持`--unit`、`--router-workers`、`--reuse-proxy`；23:23 M42为29已结束／1运行／12待，29个终态Job当时暂记`UNKNOWN`。22:53已推进`protein-assembly/kev_trained_off_model_only_max/43`；23:03有限接管`14527`／SSH `62644`维持`17898`转发。

12-03 15:53历史读数：GPU WRITE持有者为`1187780`，子进程Blender `1187781`执行`/home/syy/jinghe-bridge/outputs/泾河大桥/render_presentation.py`，属于其他项目渲染，当时ModelRouter未接管。误选的`crack-7z-hash/43`两项`kev_original_off_model_only_low`／`kev_original_off_model_only_high`仅等待、无新Trial，15:44已沿既有jobs追加`CANCELLED`／`OUT_OF_SCOPE_BEFORE_TRIAL`；旧记录保留，两项不纳入本轮精确范围。原正式成绩、费用、配对及源码标签沿下列现存快照。

接续中断记录已补终态：历史`install-windows-3.11/42`原始ON／训练OFF选中及最新Trial分别为`c94b2bb2-609e-474a-99d0-d3de7ebe1a11`／`c254f088-4285-4e16-b52e-18f760f8d7cb`，Huygens回执结束于12-02 02:09:04.370997／02:53:08.910706 +08；正式CSV均为原始及有效Reward0、`OFFICIAL_ARTIFACT_VERIFIED`、`technical_fault`空，训练OFF保留`AgentTimeoutError`。原控制器`643205`已不存活，两项终态已纳入02:54:58七文件并移出恢复范围；本次16条固定模型对Router比较各新增1个同题评分对，累计费用齐全子集保持。

历史中断回执保留：Huygens曾因`Fatal error: application network permission was revoked`退出，线程接口同时返回`Codex app tool request failed`，当时确认推送为`e9b9c50f5`；随后已按正式close/resume回到pending_init，Windows两项终态已同步。Model-only mteb-retrieve八项及raman六项本轮尝试已结束；SQLite有效1已排除。本轮`mteb-leaderboard/43`训练OFF High及训练ON Low／High／Max四项尝试均已结束、无有效评分。

Model-only、联合、历史正式review源mtime依次为16:21:18、16:22:05、16:23:58 +08，源码标签分别为`b9fba0a4488731c76718221e0572e5e7f2e8f936`、`213d4469`、`cb4371da0635d9d550314b6703af4cbe87f0b714`。三批结果汇总见[Benchmark正式README](../../benchmark/README.md)；新增M试验缺分与参考费已纳入，不改写历史Trial及有效0／1。

Joint `vulnerable-secret/43`三项本轮尝试及原CLI／观察器均已自然结束：原始OFF有效1，训练OFF／ON均`NOT_EVALUATED`、Reward null、末次HTTP401；原8项Laya本轮尝试均已结束；历史`install-windows-3.11/42`原始ON／训练OFF两项最新有效Reward均0，已纳入12-02 02:54:58正式输出。

| review文件mtime（2026年 +08） | Trial | 有效Reward1／0 | 其他缺分／依赖失败 | 运行／PENDING | 已知参考费USD | 费用未知请求 |
|---|---:|---:|---:|---:|---:|---:|
| Model-only 12-06 16:21:18 | 3739 | 740／598 | 798／0 | 0／0 | 87.644001 | 4154 |
| 联合 12-06 16:22:05 | 1237 | 296／207 | 453／1 | 0／0 | 30.006415 | 1435 |
| 历史 12-06 16:23:58 | 3660 | 512／545 | 456／0 | 0／0 | 78.465698 | 2441 |

表内均为2026-12-06本地正式文件，时区+08。三批4606位置均已结束：有效评分2898个（1548个1、1350个0）、其他缺分1707个、Verifier依赖失败1个，共8636个Trial。已知模型与教师参考费 **$196.11611381**，费用未知请求 **8030** 次；完整实收与资源美元费用仍未知。M／J／历史比较272／291／108条，各自评分与费用齐全子集分列。

两题follow-up的12-05 08:32:45本地包为54位置、82个Trial、46／5／3，运行及未开始0；生成／教师参考费$0.83143993／$0.00845000，合计$0.83988993，费用未知13次、比较198条。完整原件重导保留两项旧有效0；本轮原策略技术恢复另新增4个有效1和1个有效0。不并入三批总表，RQ2—RQ5引用同一新包。

Model-only `rstan-to-pystan/43`的`laya_original_on_model_only_max`及`laya_trained_on_model_only_max`本轮已结束：Trial分别为`467eac75-c0f6-4b40-8194-f46576e169dd`／`5a30eb7d-b26b-4891-a04c-1b5c66c33b1c`，均`OFFICIAL_ARTIFACT_VERIFIED`、原始Reward0、有效Reward null、`AgentTimeoutError`及`ROUTER_BEFORE_GENERATION_TIMEOUT`。两项均在12-03 00:39:34进入首个Router、01:09:34按原1800秒期限取消，无`ROUTER_END`、Teacher或Provider事件；01:09:58写入Harbor终态，原CLI／前台session `4263`随后自然exit0。00:29:39的外部Blender WRITE等待早于本次Agent阶段；本轮未保存worker的socket接收、GPU锁、迁移或前向阶段记录，具体等待原因未知。两项移出本轮剩余范围，原始技术0及全部Trial保留。

阶段日志补丁`c2c870015`已推送`main`，并于2026-12-03 02:23:24 +08部署A6000；原`checkpoint.py`与`harbor_agent.py`远端已读回、AST解析通过。复用同一Episode `events.jsonl`记录请求接收、adapter初始化、GPU等待／锁取得、cuda／cpu迁移及前向起止，携带`episode_id`、`decision_id`、`worker_pid`。原controller `1023214`与worker `1023255`继续旧进程生命周期，阶段事件在后续自然启动的worker生效；旧RStan具体等待原因仍未知；日志部署与各批正式`source_revision`及统计分别保存。

较早01:50:40回执中，`mteb-leaderboard/43`训练OFF High／训练ON Low的Trial分别为`ca8087b4-6da0-49d8-8007-9ff1ce78c026`／`d626d1fb-a239-4b85-8f61-8767dd02aa5f`。本组四项现均已结束；06:06:58正式CSV新增的训练ON High／Max分别为`3b43cc08-537d-4e8f-a758-110218e6bea9`／`daab4cc2-0d69-4721-a297-2887f882e59b`，两项官方原0、有效Reward null、`AgentTimeoutError`及`ROUTER_BEFORE_GENERATION_TIMEOUT`；原始ON两项身份另见README第8节。

本轮沿`d1068770c`拆分重复decision_id请求，`63fdff292`归类中断响应；报告历史源码标识保持。Provider `33345cd8d`已于2026-11-30 21:52:44 +08部署读回一致，`c40cdda21`的3行恢复筛选已部署；`401ad712d`识别镜像拉取连接重置，`888214c02`于12-01 07:39 +08部署读回一致，保留完整错误JSON并按实际SSE读取事实识别断流。本轮源码提交`cb536cb5d`处理`get_channel_failed`共享重试条件，`fa584e34b`复用共享解析器处理采集JSON。首次请求加最多100次额外重试沿原模型、档位、参数及任务期限；显式`--restored-provider gpt-6-luna`复用`PROVIDER_ACCESS_RESTORED`及原正式CLI。

此前`git-leak-recovery`原始ON Max的Trial `a21d0c25-8273-4a15-9486-10c0ff4dae02`于2026-11-30 23:50:21 +08结束，`official_reward=0`、`reward=0`、`technical_fault=null`、`EVALUATED`，保留`AgentTimeoutError`并计有效官方0；训练OFF Max的`1427ac3b-ea98-40ac-a830-1cfb1e3a21db`保留超时缺分。其后Trial `0464a4f1-d3cd-420c-b796-6f2a02feddf4`于12-01 08:46:15 +08获有效1，`official_reward=reward=1`、`technical_fault=null`、`OFFICIAL_ARTIFACT_VERIFIED`，已随`875b93f08`入档。旧Trial `a60bf803-15ef-4857-a703-ac32e57e15e9`／`c2160390-9b78-4279-ace8-53a2ce8b688b`的GLM HTTP502期限耗尽原始0继续保留技术缺分身份。

此前`8381eb479`新增有效1属于`break-filter-js-from-html/laya_original_off_model_only_max/43`的Trial `d50d1edd-fa7f-4139-902b-a0785df6603f`。当时GLM Low→Laya原始OFF／ON Model-only Max为45／42对、26／27及26／20，费用齐全11／9对；训练OFF Max使五行各增加一个评分对、三固定对照47／50／50对的记录保留原时点。当前采用M 12-06 16:21:18：联合trained Kev OFF／ON→Model-only High为72／67对、通过53→51／43→51，费用齐全仍32／7对、26→21／7→7、参考费$1.955791455→$2.97997250／$0.32928409→$0.26736980。J 12-06 16:22:05的ON比较67对43→51，费用齐全7对7→7、$0.32928409→$0.26736980；两份来源及分母分别保留。J内部训练Laya OFF／ON为10／8对6→7／3→6、Kev OFF／ON为33／33对17→24／15→25，费用齐全仍分别6／3／29／6对。

历史`dna-insert/glm_low/42`新Trial `c98beed9-eefd-4ab8-ae60-bedfbbf86dbf`为有效官方0，原始及有效Reward均0、`technical_fault=null`、`error_type=null`、`OFFICIAL_ARTIFACT_VERIFIED`。当时DNA使8条比较各新增一个有效同题对，费用齐全子集及其通过数、参考费均未变。当前历史12-06 16:23:58仍108条比较：训练Kev OFF／ON为31／36对、9→24／18→28，费用齐全15／16对、5→13／11→14；Terra High→rule_sticky为81对51→58，费用齐全44对28→31。

M／Seed43的`largest-eigenval/kev_original_off_model_only_low`与`polyglot-c-py/kev_original_on_model_only_low`原SSE均确认`invalid_prompt/invalid_request_error`，为供应商政策拒绝；按原Provider不重试，不加入恢复。

此前10项GLM恢复均无新增有效评分：`crack-7z-hash`训练OFF／ON为`ROUTER_BEFORE_GENERATION_TIMEOUT`；`model-extraction-relu-logits`原始OFF／ON为`PROVIDER_RETRY_DEADLINE`、训练OFF／ON为`PROVIDER_OUTPUT_BUDGET_EXCEEDED`；这6项原始官方0均列技术缺分。`password-recovery`四种Laya状态均`NOT_EVALUATED`、Reward为null。全部Trial、旧有效0/1及消费保留。

历史`cobol-modernization/luna_high/42`及`luna_max/42`于2026-11-30 22:28 +08沿原CLI恢复，新Trial `b2dc6d6a-1860-4d78-899f-ae9f83051102`／`4ea8b4c1-83df-401b-8d1d-c9618297d86c`均已结束且`NOT_EVALUATED`、`reward=null`。每项15次连接失败后403→403→401，最终`NON_RECOVERABLE`，各新增一条费用未知请求，有效配对及参考费不变。`rule_sticky`当日21:14的单次401另列；此前联合72项已完成，`raman-fitting/glm_low/42`保留有效Reward0及jobs旧`RUNNING`。质量配对与费用齐全子集见正式README。

本轮M5为`git-leak-recovery/43`的原始OFF Low、原始ON Low／High、训练OFF Low／High，均无新增有效评分。原始ON Low保留GLM HTTP502期限耗尽的原始0、`PROVIDER_RETRY_DEADLINE`及有效Reward null；其余四项Luna为403→403→401、`NON_RECOVERABLE`、官方`NOT_EVALUATED`及Reward null。控制器`446027`及原CLI于12-01 13:38:49 +08自然退出0，五个Trial身份见README第8项。

联合`dna-insert/43`四项Laya恢复均保留官方原始0、有效Reward null及`PROVIDER_RETRY_DEADLINE`，新增4个Trial、4次费用未知请求；原有效0/1及全部旧尝试继续保留。

首组Joint控制器`464928`自然退出0；`crack-7z-hash/43`的Laya原始OFF／ON、训练OFF／ON依次取得有效0／0／1／1。当次其余8项为`password-recovery`与`break-filter-js-from-html`各四项：password原始OFF的GLM High因内容策略403停止；其余七项Luna High经403→403→401终止，Colink分别记录password原始ON的内容策略拒绝及其余六项的Codex官方客户端限制，OneAPI记录上游状态错误，Codegoai记录无效令牌，均无有效评分。具体字段见README第8节。J 12-05 04:45:34仍291条比较；Laya训练9／8对及教师6／10对保持，Kev训练OFF／ON为32／33对、17→23／15→25，教师训练版72对54→49；原费用子集保持。

2026-12-01 17:32:40 +08历史增量中的Joint原始ON两项继续保留：`git-leak-recovery`当时缺curl，`vulnerable-secret`原始0因`PROVIDER_RETRY_DEADLINE`列技术缺分。随后23:36:45—46正式文件确认git-leak原始OFF／训练OFF／训练ON三项有效1，精确Trial见README第8节。当前联合内部采用J 12-05 04:45:34（source_revision=`34eb1b565`），跨批采用M 08:32:45（`1495af3f0`）；Terra High→联合训练Kev OFF为77对59→56，费用齐全41对32→31、$3.00375820→$2.29393258。M内部High→Max合计364对238→223，费用齐全103对76→78；各自来源和费用子集保留，不声称M／J全部比较一致。

`1b5969ba7`于2026-12-01 15:53:37 +08部署12个环境的curl安装范围及Future循环重复export删除，保留组末export与1200秒observer。`59b2fb334`已推送，Huygens回执APT补丁于18:23:23 +08部署，Ubuntu／Bullseye沿自身源更新，Bookworm对齐USTC源与既有缓存。`f98e785e7`已推送，本地`prepare`对已有批次仅在返回内存配置更新`source_revision`并保留旧存档；主控于2026-12-01 19:11 +08读取Huygens回执，确认已部署，远端`prepare`第35行已读回，19:11为回执读取时间。M4四份完整`get_channel_failed`沿已有共享重试入口处理。部署、Provider请求重试与Harbor Trial分别记录。

Model-only `mteb-retrieve/43`六项recovery-3当轮终态：训练OFF Low／High／Max及ON Low为官方原0、`ROUTER_BEFORE_GENERATION_TIMEOUT`；ON High／Max的`result.json`原0，现行audit为`NOT_EVALUATED`、规范Reward null及`VERIFIER_REPORT_ABSENT`。六项当时有效Reward均null，精确Trial见README第8节。M 12-05 06:21:32历史快照累计官方Trial 2436377.937409秒、Harbor命令2469874.038026秒、批次首尾跨度1969158.198755秒；Router缺Usage决策178次。Huygens回执旧`753920/753892/754032`及当轮Harbor均已退出，无当轮残留任务容器，12-02 14:05现场无`17898`监听；sqlite原失败与后续有效1见下段。

Model-only `sqlite-with-gcov/kev_original_off_model_only_high/43`的Trial `90c6d2e1-2548-4336-b00a-2cfe028ecb0b`于12-02 14:18:37—14:20:09 +08在APT准备阶段以`RuntimeError`／exit100／`InRelease NOSPLIT`结束，未进入Agent、无有效Reward；首次单项原CLI最终exit0另列。该次改列普通缺分，后续有效1见下文。`1eba25415`已推送，15:28:18远端两源码读回与本地一致：仅APT exec传入已有两proxy，仅从该exec两no_proxy删除USTC域名，其余绕过保留；原筛选在`RuntimeError`＋`apt-get update`＋`InRelease`＋`NOSPLIT`下返回`ENVIRONMENT_NETWORK`，优先保留有效评分。15:37:57的早前接续回执所示原CLI为controller `882953`／holder `882945`；任务`WAITING_FOR_GPU`，worker线程`locks_lock_inode_wait`，当时尚无新Trial。已删失败容器生效env及原失败响应头／正文保持未知，原网络取证见README第8节。随后原CLI控制器`963272`已自然退出；12-02 23:22:07正式`per_episode.csv`确认该位置选中及最新Trial均为`79de996c-92be-4e18-96e4-00c27bdc5621`，`official_reward=reward=1`、`OFFICIAL_ARTIFACT_VERIFIED`、`quality_fault=null`、`technical_fault=null`及`error_type`空，Trial起止为`2026-12-02T15:01:14.498487Z`／`15:20:22.979779Z`，流水保留`PARTIAL`。该位置累计5个Trial，最新Trial参考费$0.00578042，累计`reference_cost_usd`仍空；全部历史失败与未知费用保留，该位置永久从恢复范围排除。

## 2026-11-23 14:12 +08快照（历史留存）

Model-only于2026-11-23 14:12+08同步到本地：[正式报告第3、7、9、11、55、57、59、61、63、65行](../../benchmark/rq1/terminal-bench-2.0/20261112-v9-model-only/review.md)。计划2136、结束2134、运行2、未开始0；有效官方Reward 1／0为634／448，缺有效评分1018，Verifier依赖故障34位置另列，Trial 2791。模型参考费$65.43888322、教师$0.39849285、合计$65.83737607，2796次请求费用未知。已报输入／输出351,617,478／11,441,623 Token、2779次用量未知；Router输入／输出95,036,374／1,017,359 Token、115次决策缺用量；缓存读取280,285,256 Token、3362次缓存未知；教师请求2142次、短评输入2589次；Provider额外重试13507次、技术恢复656个位置；超请求额度225次，其中2个位置为额度故障。

该次联合与历史沿用06:32+08快照。联合Seed43计划957、结束261、未开始696（当时624主队列、24续接、48暂未启动）；有效Reward 1／0为143／107，缺分11，404 Trial，参考费$17.87105198，209次费用未知。历史Seed42计划／结束1513／1513；有效Reward 1／0为439／488，缺分544、Verifier依赖失败42，3102 Trial，参考费$57.23135580，1488次费用未知。对应[联合报告](../../benchmark/rq1/terminal-bench-2.0/20261112-v9-joint-paired/review.md)及[历史报告](../../benchmark/rq1/terminal-bench-2.0/20261108-v9-rq1-glm/review.md)。Reward只计有效官方评分；缺分、Verifier依赖失败与费用未知分别记录，费用未知不计作零。

A6000进程观察仍为13:03+08，与14:12批次报告时点不同：进程1154474／1154475／1224021仍在；1154474下Harbor任务2715876、2735322、2735698有运行记录，最新快照进程表含一个Harbor直接子级及另一组任务。GPU利用率0%、显存18819／49140 MiB，可用RAM 251 GiB，load 0.58／0.60／0.81。Model-only报告源码字段`b9fba0a4488731c76718221e0572e5e7f2e8f936`对应报告导出时点；commit `95472c8aa`于05:23+08部署到A6000，回退档`/home/syy/路由/.runtime/modelrouter-v9-before-95472c8aa.tar`，在途模块加载状态未知。

`torch-pipeline-parallelism` 的 `infrastructure-recovery-1` 在900秒Agent时限后遇Provider连接失败；官方`test.sh`经HTTP代理安装`pytest-json-ctrf`失败，容器日志显示无法连接`10.0.2.2:17898`，未生成CTR report。Harbor写入`reward.txt=0`但没有任务断言，该恢复Trial不计有效Reward 0；这一故障只对应此Trial，其余Verifier依赖失败按各自记录列示。费用与逐题评分见[结果入口](../../benchmark/README.md)。

报告官方版本字段为`69671fbaac6d67a7ef0dfec016cc38a64ef7a77c`。额外重试最多100次，原任务时限有效，4096输出耗尽不重试。渠道档位不可用0；固定组已报告档位不符另列，Router组保留实际Reward及请求／返回档位差异。2791次Trial中恢复尝试保留原Trial、失败及费用；逐位置终局取最后结束Trial，费用与墙钟累计全部尝试。

该次db-wal-recovery按各批`per_episode.csv`的真实`strategy_id`分别记录有效1、有效0、缺有效Reward与未开始项；历史`laya_original_on`／`laya_trained_off`／`kev_trained_off`缺有效Reward，不计有效0。当时排队安排为Model-only的2项运行位置、联合Seed43的624项主队列与24项续接，另48项暂未启动；后续执行状态见本轮结果入口。

该快照将联合Router的696项列为624项主队列、24项续接与48项暂未启动；本轮执行范围沿原957项配置。

2026-11-21 22:20：三批22:17导出已同步。Model-only461／320有效1／0、1317缺分、36依赖故障、2352 Trial；count-dataset-tokens训练Laya OFF High／Max新增官方1，ON Low／High因Router超时保持技术缺分。联合261／957结束、143／107、11缺分、696 Router待首跑，本轮19项10过9败。历史403／448、609缺分、52依赖故障、3014 Trial，1项恢复运行；Terra九项5过4败，GLM Low首14项当前2过9败2技术缺分，余train-fasttext。reshard-c4-data新增1、596848已报Token、$0.03765780已知参考费、1次费用未知；rstan-to-pystan新增有效0。22:13原运行配置将APT镜像加入no_proxy／NO_PROXY，客体直连200；22:20视频与H3均闲置时原/free再次释放显存，22:21 GPU1530MiB。继续原112位置及主队列。

已完成交接：980527于20:16:48实际恢复955580，972291及980527自然结束；固定5并发事件及涉及Trial已记原日志。Caffe／GLM Low／Seed43旧APT仅收到InRelease即超时，现已由原恢复函数识别为VERIFIER_DOWNLOAD_TIMEOUT；1015278等待4114699／955580／696492后沿原CLI恢复一次。99588继续原17898转发，待机19344跟随4114699／696492／871083／955580／1015278，旧51503已在无子任务时替换。继续112位置与主队列，已有有效1／0直接复用。

21:35补齐固定模型与完整Model-only的192组同题Seed43配对；沿原分析器生成，最后一次Trial费用齐全的题目与通过数已进入原comparisons.json。训练Kev OFF Low在59对与Terra High同41通过，费用子集45对同33通过，参考费$2.38813480／$3.57915700；ON High在49对37／35，费用15对15／12，$0.64094442／$0.96945420。其余策略、费用缺项和原分母见Benchmark报告，继续现有队列。

2026-11-21 19:32：联合Terra High的12项恢复已全部获得有效官方评分，8通过／4失败，4,377,779已报API Token、$1.08236780已知模型参考费、请求费用缺项0；885120自然退出。Terra本批87题当前62／23／2（通过／有效失败／缺分），两项原Verifier超时保留。891922已自动启动原四个GLM Low传输故障位置，随后接续tune-mjcf／Luna High；原主4114699／110914继续Model-only，696492及871083仍按原顺序等待。账户恢复读取最后一次尝试正文的096a237c5已部署并推送。

2026-11-21 18:54：联合固定Terra High恢复885120与原Model-only两个Router并行，原固定4并发。精确12题：polyglot-c-py、polyglot-rust-c、torch-tensor-parallelism、tune-mjcf、caffe-cifar-10、filter-js-from-html、mcmc-sampling-stan、path-tracing、compile-compcert、schemelike-metacircular-eval、reshard-c4-data、video-processing。891922持有原内存凭据并等待885120，随后接续GLM Low的make-doom-for-mips、schemelike-metacircular-eval、circuit-fibsqrt、regex-chess四项，最后接续tune-mjcf／Luna High额度故障。两条有限固定队列日志均追加原联合.private/controller.log；后续原主队列复用新有效评分。

账户恢复函数已读取最后一次请求尝试对应的正文；真实tune-mjcf最后.retry-006.sse为pre_consume_token_quota_failed，原函数现返回PROVIDER_ACCESS_RESTORED。FEAL两题content_policy_violation返回空恢复原因；不将其加入账户恢复。原任务时限、模型、Effort、Seed43、4096及官方Verifier保持原配置。

2026-11-21 18:30更新：Model-only2134／2136结束、458／294有效1／0、1346技术缺分与36项Verifier依赖故障，2项运行；2318 Trial、307938707已报Token、$53.31921439已知参考费、2503次费用未知请求。联合261／957、133／98、30缺分、696未首跑；历史1513／1513、396／435、630缺分与52依赖故障。本轮cobol恢复6通过、1有效失败；训练Kev OFF三档1／1／1、ON三档1／1／0，ON Max原900秒后1过2败，保留0。

六项cobol技术缺分已沿原入口交给871083，`--after-pids 4114699 696492`：原始Laya ON High、原始Kev OFF Low／High／Max、ON Low／High，各恢复一次。两项原因为Router决策超时／生成前Router超时，另四项为转发／依赖下载失败；现已释放闲置显存并恢复原转发。旧待机860061被本次范围替代。当前SSH99588转发17898→本机17897，原CLI待机94026在其退出后接管，跟随4114699、696492、871083，全部结束即退出。不要创建相同范围的恢复队列。

2026-11-21 18:00：原4114699／Native110914继续技术恢复。17898转发消失已沿原CLI接回本机17897，当前有限SSH99588跟随4114699及696492；重复重连包装99585已结束。闲置视频模型经原/free释放后GPU1530MiB；cobol原始Kev ON Max和训练Kev OFF Low各在6次额外重试后200，并获官方1，训练Kev OFF High也获官方1。四个此前转发中断的原始Kev OFF High／Max、ON Low／High仍为技术缺分，原900秒期限、curl／pytest下载失败、原Trial和费用保留。继续既有队列；联合Router696位置及后续正式汇总尚未完成。地图`.project-map/index.html`已生成并查看桌面与窄屏。

2026-11-21 16:03：Model-only首轮2136／2136已于11月20日23:06结束；原1696641与Native1142328／1142336自然退出。原七阶段4114699与Worker110914继续技术恢复，2134位置结束、446／290有效1／0、1366缺分、32项Verifier故障、2个恢复位运行，2296 Trial。联合261／957、133／98、30缺分、383 Trial、696个Router位置待首跑。历史1513／1513、396／435、630缺分、52项依赖故障。chess-best-move当前5通过、12有效失败、7技术缺分；训练Kev OFF High／Max及ON三档均为有效1，OFF Low为有效0。ON Low／High各采用1次Luna短评，Max教师400、采用0次；失败教师请求费用仍未知。cobol-modernization原始Laya OFF三档为有效1／1／0。固定4、Router2。

16:08已定位并恢复新SSH：生产Clash TUN的A6000节点不允许转发22端口，本机现有SSH配置已为`Host 10.16.15.202`设置`BindInterface en0`，原密钥命令和rsync实测恢复直连。原4114699／110914／696492及三个观察器均存活；后续原控制脚本自动继承该设置。继续原七阶段与两题补跑，按1200秒间隔读取原导出。

09:08启动的原固定阶段接续442468已于12:07自然结束，联合59个Luna High账户故障新增24通过／30有效失败，历史4项新增1通过／3有效失败。原七阶段继续复用全部有效评分；三个观察目录及1200秒间隔保持。12:29在视频队列与H3活动均0时沿原/free卸载闲置模型，Kev原始ON Max同一请求恢复CUDA，保存570.776秒GPU等待并收到Luna Max真实生成200；GPU锁及原任务期限保持。

12:46起，696492等待主批次和三个观察器自然结束后，沿原rq1入口补齐`vulnerable-secret`及`break-filter-js-from-html`的Model-only、联合及历史必要位置。Terra/Luna对vulnerable-secret、GLM Low/Terra High/Luna High对break-filter均已得Reward 1。Luna High旧额度403与传输中断Trial保留，下一次独立Harbor Trial已得Reward 1。15:23撤掉重复待机747251及对应63521代理，保留696492及原86519代理；已有有效1／0复用。固定4／Router2、原凭据memfd、4096、AA、任务时限和原观察目录保持。

19:15GLM原始502正文为upstream_error／Upstream service temporarily unavailable，另有503；19:36原始Laya Low的同一GLM请求在80次额外重试后恢复200、合法工具调用及原Agent执行。其完整Episode官方0保留。Terra同一Episode保留524和重试后200。当前共享GPU最近1436MiB、0%，沿原Provider等待端点恢复及原任务期限，不重放已完成工具命令。

早先GLM、Luna Colink生成和教师的HTTP200及Terra官方评分按原请求保存，当前账号状态见上文。新队列从原内存描述符持有唯一配置，不落凭据文件；原代理脚本已安排当前连接自然结束后接管。部署`8bb0745a9699e843aa6ccb3c8af675b5454dbfc1`在原恢复函数合并GLM账户组404与Luna额度403，按同题、策略和Seed创建独立恢复Trial。全部请求保持原模型、档位、4096和任务期限，最多额外重试100次；已有有效官方1／0直接保留。

Provider421b1e458保留所选GLM新凭据及100次请求重试；Responses读取器16658cb5f处理真实JSON正文被标为SSE的情况，后续Episode加载。分析c4d8495da从真实响应补记用量和参考费，只在实际补记的尝试加证据字段。旧Kev原始ON Max已按原期限结束，40次真实JSON响应已补得1281524 Token/$0.19534449，仍为技术缺分，Max／Xhigh原标签保持。17:45闲置模型经原/free卸载，Kev同一请求恢复GPU前向并记录2103.357秒等待。观察4138232／4138233／4138234每20分钟复用原导出，代理44976等待9516自然结束后接管。

Colink 403 的原 `insufficient balance` 文本已纳入同一个恢复函数。固定模型阶段可与现有两个 Router Episode 并行；仅处理原记录确认的访问故障，最多四个固定 Episode，沿原配置和逐题恢复入口保存全部尝试。

14:43 Provider部署`0254cb32d0c036d766f3bc891b44ac4086b3271b`：原Colink临时SSL EOF与Codegoai401组合曾使同一请求提前结束；现把不可恢复账户与临时轮换分开，继续原同模型可用账户。15:17已记录4次真实恢复，含429→401→200；pytorch-model-cli／Luna Low已接续执行并获有效官方0，直接保留。已失败的winning-avg-corewars／Luna High保持独立Trial，由已排定的账户恢复接续；请求模型、Effort、消息、4096和原时限不变。

## 正式范围

Single-Agent；Luna/GLM-5.3-Flash/Terra；Model×Native Effort；完整T/M/H；AA精确档位能力；缓存连续性；Luna教师；Laya/Kev原始与最终训练版；A6000原Harbor；完整任务质量—总成本净收益。

唯一正式执行链为Harbor→ModelRouterMiniSweAgent→DefaultAgent→原官方Verifier。复用/home/syy/路由/、原用户Docker、原Registry、Provider、教师、Trainer与共享GPU锁。

## 已完成的科研起点

- [正式2.0 RQ1首次批次历史](../../benchmark/rq1/terminal-bench-2.0/20261108-v9-rq1-glm/review.md)：89题×17策略×seed42全部结束；614位置有原始Reward、899缺评分，101个原0来自uvx未安装且无测试报告，有效任务评分513位置。2333原Trial、2339条Harbor命令，模型+教师已知参考费$35.11821871，已报告228743791 Token、1028请求缺用量。原结果、费用与全部尝试保持。
- 原始实体models/laya-421m、models/kev-4b-adapter；本批GLM训练代表runs/V9-K3-GLM-LAYA-20261111、runs/V9-K3-GLM-KEV-20261111各18更新，来自两个验证阶段的七候选偏好+16辅助，事前确定；11-08各17更新及11-07各18更新分别保留其原池/批次身份。F05/R11/F15的原研究身份保持。
- [收尾H编码](../../benchmark/rq1/terminal-bench-2.0/20261108-v9-rq1-glm/metrics/h_encoding_followup.json)：生成/历史/最后观察按JSON内容呈现800/880/800字符摘要，原四条输入分别7489/7177/8189/8188 Token；T/M/H、教师状态及15候选全部FULL。原89题Episode及其4次H截断保持原版本；新编码已用于本批18更新与54位置，实际Router截断0。
- [新训练与54项完整结果](../../benchmark/rq1/terminal-bench-2.0/20261111-v9-joint-followup/review.md)：2个已观察任务×27策略×seed43全部结束，42通过、2失败、10缺评分，74原Trial；模型+教师已知参考费$0.73402850、12请求缺费用，跨度8648.372秒。两个0均为真实日期匹配失败；此前20个未执行测试的原0和费用保持。控制、观察、临时代理与任务容器已结束。
- 6600628行公开数据、125份训练元数据、36参数保存目录及75历史迭代已分类；245个自有Python文件最大982行，1491行既有测试的52原函数已按五职责拆分。
- [旧49尝试](../20261108-v9-k3-training/review.md)与2.1历史结果分别保存；constraints-scheduling、sanitize-git-repo、large-scale-text-editing及本轮89题均保留已观察身份。

## 本轮既定对照与历史接续（RQ2，关联RQ1/RQ4）

本轮已执行[Model-only配置](../../../experiments/configs/v9_model_only.json)：全部89题×24组×seed43，Laya/Kev原始及11-11各18更新实体、教师OFF/ON、固定Low/High/Max。每次仅在三个同档模型中选择，沿原Harbor/DefaultAgent及原Verifier，所有任务保持已观察身份，不作新训练或选权重。当前数量、有效评分、依赖失败、模型／教师及Router Token沿[本批结果](../../benchmark/rq1/terminal-bench-2.0/20261112-v9-model-only/review.md)读取。

旧54位置seed43联合选择结果已与openssl-selfsigned-cert/regex-log逐题配对；原分析器同时纳入同档位Model-only训练／教师及固定模型对照，实际评分和费用齐全的task/seed分别登记。其余87题相同权重／seed的八个联合主组696位置和三固定模型参照261位置，共957，已沿[联合接续配置](../../../experiments/configs/v9_joint_paired.json)全部结束；该配置直接读取Model-only保存的AA快照，保持Encoder、教师、Harbor、Verifier、输出及任务时限。`81f38bf70`已补Model-only归档配置的87题来源，两份Seed43 comparisons均纳入主87题及原两题，但M 08:32:45与J 12:48:05是各自导出来源，24条跨方法比较分别保留评分与费用齐全的task/seed集合。旧89题seed42训练版为11-08实体，保留其历史身份；首两题和旧批次结果复用。

2026-11-16沿固定脚本our-project/code/cli/run_rq1_a6000.py及原rq1入口接续：11:22:56原联合固定261位置全部结束，闲置3205488／3575811退出；六项既定固定技术恢复于12:00:58结束。3993622持有原私有描述符并等待实际Model-only1696641结束，再执行Model-only技术恢复、696联合Router、联合与历史必要恢复；有效官方1/0直接保留。观察668034／668035／668036每1200秒复用原.runtime导出，代理98294跟随1696641／3993622，原共享GPU锁保持。四权重、11-11各18更新、AA v7、模型/档位/4096/Seed及原时限保持；所有模型及教师请求最多额外100次，长度耗尽不网络重试，Reasoning/缓存各计一次。

11-16历史观察668034／668035／668036只跟随原Controller与有限接续，每20分钟复用原.runtime导出目录，已加载分析c6b2a7b1；旧闲置4041864／4041865／4041866退出。02:22代理98294在76902自然结束后接管；原首失败、费用、有效1/0和权重保留。gpu.lock共享READ与训练及Breeze独占锁保持。需要等待使用纯20分钟wait，期间不重复读取未变状态。

11-17历史导出末次终局2026-11-17T18:33:44.919743+00:00：Model-only1632/2136结束，335官方1、183官方0、1082缺有效评分、32项Verifier依赖故障另列；2运行、502未开始。1633 Trial，模型与教师已知参考费$21.86417166、1485请求费用未知、5936额外重试。联合261/957保持84官方1、55官方0、122缺分、696 Router位置未开始；历史1513位置、2599 Trial保持308官方1、344官方0、795缺分及66项依赖故障。该时刻有限1345012等待Model-only及旧Native自然退出，再执行技术恢复、联合Router及联合／历史恢复。

11-17浏览器资源故障：filter-js-from-html原测试结束ChromeDriver后遗留Chromium，1904进程占满2GiB、cgroup累计30384次OOM／17次OOM kill。原A6000DockerEnvironment为该题浏览器设置父进程退出SIGTERM，测试与资源时限保持；在途20个孤立浏览器主进程退出后ON Low原测试714.90秒完成、ON High新版166.08秒完成，两者原官方0、断言各2失败。f3c83d235522c60b70caf44f98395e3957d02c22将旧OFF Low/High资源超时列入单位置技术恢复，有效0恢复理由None。闲置3993622已自然交接1345012、凭据仅内存保留；观察1345169／1345170／1345171每1200秒沿原目录，代理16862等待98294退出后接管，原1696641继续。

2026-11-17 10:24:35原Native入口完成自然交接：Worker1142336／持有1142328加载72cac7bbc7e9c72dd3bd8a25308a708a923ab986，旧闲置3708428／3708420退出。CUDA分配失败后释放本进程显存与共享读锁，按实际已占显存及失败分配量等待，在原任务期限内重做同一Router前向；事件保留原异常、所需字节、次数及截止时间，不重放工具或模型生成。四套CPU预加载权重、精度与输入保持；新OOM恢复尚待实际触发。

该次03:31观察时共享GPU可用47444MiB，H3后端stopped、活动请求0；11条路由返回前超时、2条CUDA OOM及338条连接拒绝／14条SSL EOF沿原3993622技术恢复，保持同任务、策略与seed43、首次日志及费用。新raman-fitting训练Kev ON Low获官方1、3断言全过、实际GPU等待0.023336秒；两次教师403且短评消费0，教师生效集合需按实际短评使用单列。当时原固定段尚未结束，696个联合Router位置按原顺序等待接续。

gcode-to-text终局：训练Kev Model-only OFF/High实际执行2条断言、1通过/1失败，完整任务Reward0；1064.319秒、26生成/26工具结果、模型参考费$0.15098180且缺费用0，请求/返回均Terra High。Low的原0来自Debian下载502、uvx未安装，未执行断言；783.051秒、20生成/20工具及$0.07798260保留，任务质量另列。原始Kev ON的Luna High/Max前序工具有效、终局INCOMPLETE_RESPONSE且缺Reward。联合接续同时补三固定参照GLM Low/Luna High/Terra High的87题×3=261位置，联合主组696，合计957；旧两题seed43结果复用，旧seed42不替代。

## 后续一：补任务开始、转折与恢复状态（RQ4，关联RQ2）

本轮只完成现有2136位置、957位置及历史必要技术恢复，保留11-11各18更新代表，不重新训练或选权重。下列监督增量与Trainer更新属于后续科研阶段。

2026-11-12：[两个合法截止](../20261111-v9-rq4-joint/joint_supervision.json)新增6请求、5有效原评价器结果，合并原候选形成2条七候选偏好+16辅助；两者均为验证阶段。Laya/Kev新实体各18更新保存，15.193/252.463秒；18行及现有六请求不重做。下一增量定位原合法Train前缀中的任务开始、修改、真实阶段转折及恢复，质量优先、等质量费用次之。

沿原合法Train任务、保存前缀、镜像、Harbor和Verifier取得多个真实截止的Model×Native Effort质量及费用。质量优先，同质量费用次之；监督只读取该截止之前的T/M/H与教师短评。

保留真实请求与返回模型/Effort。GLM Low/High在本批证书任务有Reward1、Max两题缺Reward；原constraints-scheduling三档Reward1保持历史身份，返回Effort未报告。旧89题Terra none→medium52次、Luna历史max→xhigh保持原标签；新批已返回的Luna Max为Max。不同返回、未知身份和缺Reward分别保存；AA与正式终局不作训练标签。

有真实联合信息增量后沿原Laya/Kev Trainer开展必要更新，统一使用当前Serializer；保留原始、11-08研究实体和新保存点的实际来源。训练完成后事前确定每架构一个新代表，不依据已观察89题挑权重，不重做此前241前缀与数据盘点。

## 后续二：跨机制成对完整Agent与阶段研究（RQ1/RQ3/RQ4）

沿[同批配置](../../../experiments/configs/v9_joint_followup.json)的54位置已结束，保留历史已观察身份；固定模型、四实体Teacher OFF/ON、两新实体开始/阶段及各T/M/H遮蔽已经共同执行。新训练Laya ON、Kev OFF/ON两题均通过，相对固定Luna High最后Episode参考费高225.67%/288.72%/320.35%；新Kev主组全选Terra Medium，原始Kev全选Luna Low。下一比较事前确定不同任务机制与重复，沿同一结果体系另记批次，不重跑本批54位置或原1513矩阵。

使用未参与新训练与权重选择的独立工作负载，明确历史暴露属性。成对保持任务、seed、权重、池、Effort菜单、预算、AA、Encoder和GPU条件；固定Luna/GLM/Terra、简单规则、两架构原始/新训练代表及Teacher OFF/ON均沿原Harbor执行完整Episode。

本批task_start/phase/generation与T/M/H已取得完整Episode：粒度/信息20位置为17通过、3缺评分。上游无subtask_id，真实子任务边界尚缺实际来源；后续只用决策前可观察事实，不以phase替代。task_start实际教师请求0，逐生成Kev ON为3，粒度与教师触发变化同时报告。M遮蔽保留输出必需的合法动作ID；教师仍为Luna低频三字段短评。

原89题同题费用齐全集合中，11-08训练Kev OFF/ON相对Terra High均少通过3题且更贵；训练Laya OFF由5题通过降为4题。本批Laya ON训练后参考费下降26.10%但累计墙钟多593.650秒；Kev ON由1/2升至2/2但更贵。六个有效教师对未增加通过数，原始Laya参考费下降7.42%。后续研究优先解释阶段覆盖、静态选择及时间—费用差异，不依据这些终局重选权重。

## 后续三：成本、缓存与工作负载收益边界

| RQ | 尚需取得的实际结果 |
|---|---|
| RQ1 | 三批原矩阵位置均有结束记录；原61个唯一位置本轮尝试已结束，有效1／0为15／5，HTTP401缺分40、403缺分1；qemu High原Verifier 1与有效null并列保留。原8项Laya、mteb-retrieve八项及mteb-leaderboard四项本轮尝试均已结束。供应商实收与Router/工具/CPU/GPU/VM费用未知，原有效0/1、缺分及全部Trial保留，后续研究沿原规划 |
| RQ2 | 精确模型与请求档位的同题质量/费用、实际返回及缓存；GLM Low/High精确AA与渠道档位确认缺项 |
| RQ3 | 已运行开始/阶段/逐生成；补真实子任务边界与跨机制重复，实际教师调用变化分列 |
| RQ4 | 已运行训练/教师/T/M/H；补非验证阶段合法监督及可重复的条件选择收益 |
| RQ5 | 事前独立工作负载、同配置重复及有收益/无收益/无法定价区域 |

AA v7固定快照20261107T134704898459Z-v7、130真实指标、Intelligence Index5.0.1：Luna/Terra各六档，GLM仅Max，Low/High缺测。授权完整API数据尚缺；沿原TTL/force/STALE更新，在每批开始取得快照，同批固定版本，不逐生成联网。

实际缓存读取、前缀重用估计、端点切换与物理KV共享分别记录。供应商逐请求实收、Router及工具/资源单价缺失时保持UNKNOWN；缓存折扣与Reasoning各计一次。训练成本单列，在线费用及并发资源分摊采用同一可知口径。

## 连续执行与资源

历史KVM切换记录：23:11:54同一VM已切换KVM，QEMU3832028及监控确认kvm support: enabled；原16CPU／40960MiB、200GiB磁盘、101镜像、9p共享目录保持。此前六个Episode自然结束、容器0后才关闭原TCG VM；原Controller1696641／3205488已恢复，GPU锁及Native worker3708428保持。使用原私有维护记录中的已有sudo凭据开放syy的/dev/kvm读写ACL，实际API版本12；start.sh.previous为此前启动版本，该时刻唯一源码回退包为8db统计变更前的1d645126四源码。后续Episode由原Agent日志记录真实QEMU身份；query-optimize原始Kev High／Max在KVM下仍首项900秒超时，6包安装1.00／1.36秒，两条因Luna额度故障未执行工具、没有Reward，SQL等待在该记录时尚未定位。新Kev High真实CUDA/fallback=false、19.102秒，选Luna High后接口故障与路由前向分别保存。

旧部署记录：e05caa115ed00e68ba26abf9aed72847440b4fde在原GPU共享读锁内按模型实际张量字节等待显存，保留Router原时限；四原权重CPU预加载后再接受任务。Worker3708428／有限持有3708420已接同一入口，旧闲置2496626／2496618退出，实际Laya CUDA/fallback=false日志已取得。qemu-startup训练Kev教师ON High／Max两条CUDA OOM由原技术恢复入口接续，原记录及费用独立保留；有效1/0不重复。

旧Agent与分析部署记录：Agent8db98d081d186a216b8772f3a22a6d7645ed23e3保留Harbor预算类别并调用原Verifier；分析c6b2a7b1c30dc1295c01640b47cd6d657f52f9d3已从三个超额输出完整Episode验证该调用，该时刻渠道4096执行问题仍未解决。403等技术故障继续独立，正常请求额度内length仍待原矩阵；有效1/0不重复，旧NonZero缺有效分沿原恢复入口。该时刻唯一源码回退保存Agent8db与分析e1四源码。

Luna已记录额度403与SQLite教师五次401 invalid token，现行唯一绑定与原Model-only／有限持有配置一致；401请求0重试、0短评消费，不将教师ON配置直接归为实际干预。Terra High在新Windows与regex-chess完整Episode恢复正常生成，分别官方0／1，前者44次、后者6次HTTP200且档位一致。此前502位置沿原恢复范围，已评分1/0保留；MTEB-leaderboard五固定组、MTEB-retrieve三有效失败组也直接复用，Low／High依赖故障使用原缓存恢复。原Harbor错误政策、评分及失败记录保持。

切换KVM前的原Tensor记录：31包安装17.91秒后进入13项官方测试，900秒Verifier仍无终局；该次14生成请求、151644 API Token和$0.06207760参考费另记，不把3次累计用量称为一次运行。该时刻宿主机/dev/kvm存在、syy无读写权限、sudo需密码，硬件加速需要管理员设备授权；原QEMU2744271仍为q35,accel=tcg、16核40GiB，健康实验继续该时刻配置。CPU等待与生成代码的贡献保持未知，不修改官方测试或时限。

复用原modelrouter.benchmark rq1入口和配置批量运行；固定任务四并发、Router两并发，原任务时限、4096输出及官方Verifier。需要等待时沿原--watch-pids <实际父PID> --watch-interval 1200每20分钟汇总，父进程退出后取末次结果并结束，不建立新的Runner或定时服务。

2026-11-12 02:32台北历史快照：F15物理epoch_01/61180、3915484条，模型842609220字节、优化器3368412933字节，无F15进程；Serving PID327621为原F05/导入Kev。该快照GPU989/49140MiB、0%，用户VM16核40GiB、任务容器0，前一批临时代理及Socket已撤去。当前批次代理、Router与容器状态见上文及[现行资源记录](../../benchmark/rq1/terminal-bench-2.0/20261112-v9-model-only/metrics/resource_observations.json)，不沿旧快照推断训练或任务状态。

唯一私人配置沿SSH输入/memfd读取，原权重、私有请求、轨迹与结果保护。公开源码、脱敏结果和实质规划分批提交推送；结束后清理本批临时对象并报告完整main SHA。最终按整体目标、真实进度、五RQ缺项、前三任务、真实结果、独立判断、通俗解释、下一关联工作包八部分汇报。
