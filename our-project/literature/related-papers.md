# 模型路由与 KV 缓存相关论文表

整理范围：围绕“任务级成本感知的模型与推理档位路由”，并纳入最直接的 KV 缓存、Agent 执行和编排相关工作。论文定位依据标题、摘要和可获得的正文内容整理；“与你的关系”用于界定研究边界，不等于完整的文献优先权结论。

## 一、最直接相关

| 论文 | 时间 / 来源 | 研究对象 | 核心做法 | 与你的方案的关系 |
|---|---|---|---|---|
| [Hard Issue, Weak Model, or Bad Run?](https://arxiv.org/abs/2611.08285v1) | 2026-11 / arXiv v1 | 编码 Agent 失败预测、切换和重试 | 分开比较问题难度、模型能力与单次运行波动，并用留出运行评估选模 | **预测与动作对照**：问题难度诊断得分总体 AUROC 0.924，轨迹预测为 0.624–0.630；两个旧 Llama 模型的重复运行试验中，按历史逐问题选模型提升 0.09 个百分点，95% 区间 −0.36 至 0.63。固定升级提升 6.91 个百分点需额外尝试并假设完美失败识别。共享库 `L0384/v01`（89/S；[PDF](https://github.com/sxyq/Project-Code-Generation/blob/93982f9ac0a66aa54fa5974553aefb4fc9b0585e/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0384_Hard_Issue_Weak_Model_or_Bad_Run_arxiv-v1.pdf)）。 |
| [The Control-Flow Tax: Specialized Decision Routing for LLM Agent Workflows](https://arxiv.org/abs/2611.32365v1) | 2026-11 / arXiv v1 | 文档工作流的有限动作选择 | 固定 Sol 生成器，比较 Jev 和通用模型负责下一步骤及文件存在性判断；统计选择与后续生成的参考费用 | **决策开销近邻**：四项文档任务 480 次有效运行，含 10 次请求上限终止；Jev E2 相对各自 Sol 对照费用下降 40.5%–49.6%。费用按固定单价计算，文档质量未独立盲评；没有切换生成模型或原生推理档位。共享库 `L0376/v01`，82/A。 |
| [Partial Routing](https://arxiv.org/abs/2611.33402v1) | 2026-11 / arXiv v1 | 编码 Agent 的动态子任务委派 | 从主模型与工作模型的历史轨迹提取子任务、质量与费用画像，指导主模型在共享工作区内委派 | **动作粒度近邻**：ViBench 10 个留出应用各 3 次，Terminal-Bench 4.0 的 23 个留出任务各 2 次；δ=0.75 的后者通过率 60.9%、$1.19/题，独立主模型 54.3%、$1.17/题。委派使用独立工作模型，不是同一智能体内切换原生推理档位。共享库 `L0382/v01`（87/S；[PDF](https://github.com/sxyq/Project-Code-Generation/blob/72eb843f655199df611efc4df9a3f920d8346503/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0382_Partial_Routing_arxiv-v1.pdf)）。 |
| [SHADOWPREFILL: Keeping Your Next Model Warm for Per-Step Model Routing in Agentic LLM Serving](https://arxiv.org/abs/2611.13176v1) | 2026-11 / arXiv v1 | Agent 逐调用模型切换与前缀缓存 | 借用目标模型服务实例空闲容量，在候选模型侧预计算前缀；完整控制设计主要通过轨迹仿真评估，vLLM 原型仅实现部分机制 | **缓存成本近邻**：SWE-bench 两模型对的回放中切换调用时延下降 6.5% 和 5.4%，总调用时延下降 3.7% 和约 0%；原型负载增大时有变慢情况。收益需服务端调度控制，计费按缓存输入 1/10 价格估算，不能当成黑盒 API 的实际账单。共享库 `L0375/v01`，84/A。 |
| [Agent-as-a-Router: Agentic Model Routing for Coding Tasks](https://arxiv.org/abs/2606.22902v3) | 2026-06 / arXiv v3 | 编码任务流中的模型选择 | C-A-F 将已验证的任务反馈写入记忆，供后续到达任务选择模型；ACRouter 组合微调策略、验证器与向量近邻记忆 | **直接先例**：在编码 Agent 场景研究任务流反馈与模型路由；其 action 是每个到达任务选一个模型，不是同一任务内部逐次模型调用，也不含 Native Effort 联合动作。代码路由结果与本研究 Harbor 完整任务结果分开；正文证据及数据口径见下节。共享库 `L0354/v01`（91/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/7ea39b7e6867b3181c475b157fba34597acf1520/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0354_Agent-as-a-Router_arxiv-v3.pdf)）。 |
| [Budget-Aware Agentic Routing via Boundary-Guided Training](https://arxiv.org/abs/2602.21227v1) | 2026-02 / arXiv v1 | 含 AppWorld 的长程交互 Agent；逐步在 small/large 间选模 | 双边界难度剖分、BoSFT、BoPO 与硬预算解码；用成功率—公开价费用衡量 | **直接先例**：AppWorld 编码 Agent 上的逐步模型路由和每任务预算已被研究；不含 Native Effort/KV 联合动作，美元结果排除路由器费用，也不是 admission 前成本预测器。共享库 `L0306/v01`（90/S）：[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c019ef0479c214cd1f1fa10dd7fb1e1cffaff6af/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0306_BAAR_arxiv-v1.pdf)；[arXiv v1](https://arxiv.org/pdf/2602.21227v1)。 |
| [Scrouting: Cost-Aware Routing of Coding Agents by Scouting the Repository First](https://arxiv.org/abs/2608.04804v2) | 2026-08 / arXiv v2 | SWE-bench Pro 仓库修复；先 scout 再选 fixer | 7B searcher 输出经沙箱处理的 handoff；résumé router 用任务文本和 searcher 隐状态挑选首个达阈值的 fixer | **直接近邻**：SWE-bench Pro Python 266 题上路由系统解 159 题、$0.230/solve；固定最便宜 Kimi + 同一 handoff 也解 159 题、$0.227/solve，未显示路由增益。单次选择发生在 scout 后，不是同一 Agent 逐生成路由，也不含 Native Effort。共享库 `L0370/v01`（88/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/6d500f6b7a/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0370_Scrouting_arxiv-v2.pdf)）。 |
| [Handoff Curves: Initial Selection, Later Handoff, and Supervision Targets in Multi-turn LLM Routing](https://arxiv.org/abs/2610.15993v1) | 2026-10 / arXiv v1 | 多轮任务初始模型选择与一次永久 handoff | 在已采集 handoff 步点逐次完整运行，比较相同 router 下 initial selection 与 later handoff 的终局成功和 billed cost；另比较单调投影标签及 forward targets | **RQ1/RQ3/RQ4 直接近邻**：34,204 次完整执行主要来自 BFCL、MultiWOZ、τ-retail；35B 主比较在 BFCL/MultiWOZ 未建立 later handoff 效用增益。TwinRouterBench SWE 静态子集仅40题；另有独立 dynamic SWE-Verified-100 运行包报告79/100。没有 Native Effort，主要三数据集不是 Coding Agent。共享库 `L0371/v01`（85/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/97ce1a35bc49c1caceb7c5586681f3ae1d30fefc/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0371_Handoff_Curves_arxiv-v1.pdf)）。 |
| [Agentic Routing: The Harness-Native Data Flywheel](https://arxiv.org/abs/2607.11399v1) | 2026-07 / arXiv v1 | Harness 内逐步单模型/多模型选择，并将运行反馈用作训练数据 | LightGBM 冷启动；互补 proposer 集合与 aggregator；记录区分路由前预测、动作、执行结果及成本 | **RQ1/RQ3/RQ4/RQ5 系统设计近邻**：DRACO 同 Harness 单模型 52.33/$0.3729，固定 Opus 为52.36/$0.6559；固定 proposer ensemble 为60.82/$0.3766，Fable 5 为59.80/$1.2122且覆盖94/100。多数 ensemble 表不是逐题动态组装；无 Native Effort，主结果不是代码生成基准。共享库 `L0372/v01`（87/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/55fa4fb5a897b722264209a4a8fc9372420f728f/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0372_Agentic_Routing_arxiv-v1.pdf)）。 |
| [Whose turn is it? Context-guided model routing for stateful agents](https://arxiv.org/abs/2610.19292) | 2026-10 / arXiv v1 | 状态化表格 Agent；在用户轮次开始前从二候选中选择整轮模型 | 零样本比较有/无历史、升级/降级与固定模型；候选对覆盖模型规模、Provider 和同模型 Opus high/low effort | **直接先例**：已验证用户轮次级历史路由，并含同模型不同 effort 对照；不能据此主张历史状态或原生 effort 配对是首次涉及，也不能外推为 Harbor 代码 Agent 的逐生成路由结果。正文证据、成本口径与边界见下节。共享库 `L0356/v01`（79/A）：[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/d06a8835cfa8db1b78219af3aaee4e21fdc298db/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0356_WhoseTurn_arxiv-v1.pdf)；原文 [arXiv v1 PDF](https://arxiv.org/pdf/2610.19292v1)。 |
| [Unified AI Gateway: A Framework for Joint Model Routing and KV Cache Management](https://arxiv.org/abs/2609.06940) | 2026-09 / arXiv | 端—边—云 AI Gateway | 请求级联合选择模型、执行位置和 KV 缓存动作；覆盖直接复用、跨模型映射、传输、压缩、边缘 prefill 和重新 prefill；用解析仿真评估 TTFT 与输入成本 | 最接近的系统框架。它把缓存状态和模型选择放在一起，但目标是延迟/输入成本/资源约束下的系统联合决策；没有建立“预计完成轨迹数 × 单次成本 × 成功概率”的任务级路由，也没有验证在线模型路由器 |
| [INFRAMIND: Infrastructure-Aware Multi-Agent Orchestration](https://arxiv.org/abs/2606.11440) | 2026-06 / arXiv v2 | 多 Agent 编排 | 请求到达时选协作图；每次调用前刷新队列、KV cache、时延与剩余时间，再联合选模型和提示策略；模型内使用固定 EDF 排序 | 其目标是延迟预算下的质量与按时完成，不是代码任务、服务商原生推理档位或整任务美元成本；既有 v1 图像需标明版本 |
| [MeterRouter](https://arxiv.org/abs/2611.34327v2) | 2026-11 / arXiv v2 | 有金额预算的多 Agent 模型与通信选择 | 按已用费用逐步决定角色、模型、连接与结束，先模仿轨迹再强化学习 | **预算路由近邻**：五项测试中，MBPP+ 为 138 个函数任务；五项平均准确率 66.72%、每题 $0.00256，MasRouter 为 66.80%、$0.01415。新增模型和价格实验需要训练，未覆盖原生推理档位。共享库 `L0383/v01`（85/S；[PDF](https://github.com/sxyq/Project-Code-Generation/blob/6106692162244a97e7310b59f125b0a9f76bf632/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0383_MeterRouter_arxiv-v2.pdf)）。 |
| [MTRouter: Cost-Aware Multi-Turn LLM Routing with History–Model Joint Embeddings](https://aclanthology.org/2026.acl-long.2045/) | 2026-07 / ACL 2026（arXiv 于 2026-04 提交） | 长程 Agent episode；一个 turn 是一次模型调用与动作 | 六模型候选下，以离线 history–model 联合编码估计终局表现；按预算逐调用选择模型 | **模型调用级直接先例**：已覆盖任务内逐调用模型路由与终局质量—累计费用目标；共享库 `L0298/v01`（94/S）。缺原生 Effort 联合动作且非代码修复评测。[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/e79a64350034eae53a2f33ed317c4f447651ca3b/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0298_MTRouter_ACL2026.pdf) |
| [JevAgentHarness: Benchmarking, Deploying and Training Decision Models That Share Control with LLMs](https://arxiv.org/abs/2610.21412) | 2026-10 / arXiv | Agent Harness 决策委派 | 评测并训练决策模型处理 Agent 运行中的工具选择等决策，并按置信阈值交还 LLM | 已覆盖软件 Agent Harness 内的轻量决策模型协同；研究对象是动作/工具决策，不等同于完整 Model×Native Effort 的模型路由 |
| [Serving agentic workloads at scale with vLLM x Mooncake](https://vllm.ai/blog/2026-05-06-mooncake-store) | 2026-05 / 工程报告 | 长程 Agent 服务 | 分离 prefill/decode，并利用 Mooncake Store 管理长上下文 KV 状态 | 为你的缓存实验提供系统背景和长程 Agent 场景；没有提出任务级模型选择方法 |

## 二、模型路由与任务级成本

| 论文 | 时间 / 来源 | 研究对象 | 核心做法 | 与你的方案的关系 |
|---|---|---|---|---|
| [AutoMix: Automatically Mixing Language Models](https://arxiv.org/abs/2310.12963) | 2023-10 / NeurIPS 2024 | 查询级模型选择 | 先用小模型生成，再依据自验证结果决定是否调用大模型 | 代表“查询难度/置信度”路由；缺少完成任务所需调用次数和缓存状态 |
| [HyDRA: Hybrid Dynamic Routing Architecture for Heterogeneous LLM Pools](https://aclanthology.org/2026.emnlp-industry.82/) | 2026-10 / EMNLP 2026 Industry | 异构模型池按能力需求路由 | 预测 query 的推理、代码、调试与工具需求，选择满足需求的最低成本模型；能力预测器与模型目录解耦 | 已有动态能力匹配及模型目录扩展方案；在 SWE-bench Verified 上报告相对 always-strong 的成本节省，不能把异构池或 K=5 本身作为独立创新 |
| [Hybrid LLM: Cost-Efficient and Quality-Aware Query Routing](https://arxiv.org/abs/2404.14618) | 2024-04 / ICLR 2024 | 查询级路由 | 估计不同模型的质量差距，在质量约束下分配查询 | 与你的质量—成本约束相近；粒度仍是单次查询，未刻画长程任务轨迹 |
| [FrugalGPT: How to Use Large Language Models While Reducing Cost](https://arxiv.org/abs/2305.05176) | 2023-05 / 论文 | 级联与模型组合 | 通过模型级联、提示优化和选择器降低调用费用 | 说明成本感知路由已有成熟主线；你的差异要落在任务完成成本和轨迹预测，而不是再做一个普通选择器 |
| [RouteLLM: Learning to Route LLMs with Preference Data](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5503a7c69d48a2f86fc00b3dc09de686-Abstract-Conference.html) | 2025-05 / ICLR 2025 | 单次 query 的强/弱二模型路由 | 由 Chatbot Arena 偏好预测强模型胜率，再按 α 选择一个模型；用 CPT/APGR 表达强模型调用比例与质量差距 | 查询级偏好路由的直接基线，不评价长程 Coding Agent、Native Effort 或完整 Episode 成本。共享库 `L0369/v01` 为 83/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c64f6103beae75e905c16f1d5f3c73a6047dfa69/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0369_RouteLLM_ICLR-2025.pdf)。 |
| [Route-to-Reason: Efficient LLM Routing for Reasoning Tasks](https://arxiv.org/html/2505.19435v1) | 2025-05 / arXiv | 模型与推理策略选择 | 联合选择模型和推理策略，面向推理任务控制成本与效果 | 与“模型 × 推理档位”直接相关；你的工作需要进一步证明任务级轨迹成本是额外且必要的信号 |
| [R2-Router: A New Paradigm for LLM Routing with Reasoning](https://proceedings.mlr.press/v306/xue26h.html) | 2026-09 / ICML 2026 | 单次 query 的模型与输出长度预算联合选择 | 以模型特定的质量—费用曲线搜索 LLM × token 预算组合 | **方法参照，80/A**：提示式输出预算不是 Provider 原生 Effort；R2-Bench 覆盖一般知识、数学、科学与 RAG 查询，不是项目级 Coding Agent。共享库 `L0319/v02`；[PMLR 正式 PDF](https://github.com/sxyq/Project-Code-Generation/blob/09054e7e8b97cc951d7f9114e30b1f364653d95f/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0319_R2-Router_PMLR-2026.pdf)。 |
| [How Do AI Agents Spend Your Money? Analyzing and Predicting Token Consumption in Agentic Coding Tasks](https://arxiv.org/abs/2604.22750v3) | 2026-04 / arXiv v3 | 编码 Agent token 成本与事前自预测 | 500 个 SWE-bench Verified 任务、8 个模型；最高自预测相关约 0.39 且系统性低估 | **邻接成本/预测证据，非路由方法**：成本波动和输入 token 占主导；不支持以自预测驱动模型选择并宣称整任务降本。共享库 `L0353/v01`（81/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/0dee4338bc832f97825a6f17e8fe15a4eacafb27/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0353_Agent-Token-Consumption_arxiv-v3.pdf)）。 |
| [Prompt-Induced Waste in Coding Agents: Reasoning, Effort, Harness Design, and End-to-End Cost](https://arxiv.org/abs/2608.01347v6) | 2026-09 / arXiv v6 | 编码 Agent 的提示、推理投入与 Harness 成本 | 在 24 个任务上比较模型、effort、prompt 与 Harness，报告成功和每成功任务成本 | **重要边界证据**：effort 的收益受模型、任务、提示和 Harness 交互影响；论文未评估模型路由器。共享库 `L0355/v01`（93/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c9d66f777987cf574415b20725ddd221b2ffbe0e/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0355_Prompt-Induced_Waste_arxiv-v6.pdf)；[arXiv v6](https://arxiv.org/abs/2608.01347v6)）。 |
| [Analyzing and Mitigating Cost-Inefficient Behaviors in Coding Agents](https://arxiv.org/abs/2609.30725v3) | 2026-09 / arXiv v3 | 编码 Agent 执行轨迹中的费用行为 | 300 个 SWE-bench Verified 任务、1,200 条轨迹；识别重复检索、相似脚本生成、重复测试。Table 1 报告三类行为合计占每任务 LLM 货币费用 6.86–22.75% | **邻接成本证据，非路由方法**：四种配置；费用不含执行时间和硬件成本，Table 15 显示技能摊销后多数节省消失。未评估模型路由、原生 Effort 选择或事前总成本预测。共享库 `L0360/v01`（81/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/a9bef2f940a83dda661df776512d0565bf4ef437/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0360_Cost-Inefficient_Behaviors_arxiv-v3.pdf)；[arXiv v3](https://arxiv.org/abs/2609.30725v3)）。 |
| [Interpreting Coding Agents Through Their Behavioral Trajectories](https://arxiv.org/abs/2611.17440v1) | 2026-11 / arXiv v1 | 编码 Agent 工具轨迹 | 解析 143,209 条轨迹，比较解决率接近的配置及固定原生推理档位 | **行为分析先例，非动态路由**：模型、框架和档位影响可观察工具行为；500 个动作以六模型共识作参考标签。行为与 token 费用、延迟的关系留待后续研究。共享库 `L0368/v01`（82/A）。 |
| [TRACE-Router](https://arxiv.org/abs/2607.22465) | 2026-07 / arXiv | 任务级在线路由 | admission 时 contextual UCB 选模型并 pin 整条轨迹；延迟 reward=(acc, latency) | **任务级粒度最近邻**；不做事前成功/token/$ 预测，无 effort 轴，质量以标量化偏好表达 |
| [SWE-Router](https://arxiv.org/abs/2607.00053) | 2026-06 / arXiv | SWE Agent | 弱模型跑 K 步后按部分轨迹 continue/escalate；Route-AUC 0.780 | 非 k=0 事前；c_i 视为常数；Table 1 显示更强模型 $/success 更高（与“成本反转”方向相反的证据） |
| [TACIT-Switch](https://arxiv.org/abs/2608.27911) | 2026-08 / arXiv | 多环境 Agent | 自适应时点一次性 cheap→strong handoff；max 成功 s.t. 预算 | 约束方向与“质量约束下最小成本”对偶；需 teacher 删失标注 |
| [TwinRouterBench](https://arxiv.org/abs/2605.18859) | 2026-05 / arXiv v2、v5 | Agent 路由评测 | 步级前缀 tier 分类 + SWE-bench Verified 动态轨真实 API 费用 | 静态轨 970 步/520 实例；动态实验为固定 100 题，训练策略 75/100、$25.66，对照 74/100、$54.73；罚金单独计算。标签按固定模型池与历史前缀条件构造。共享库 `L0304/v02`（91/S；[v5 PDF](https://github.com/sxyq/Project-Code-Generation/blob/8b13376b45301a457a76daceafd9c5d3f453cb89/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0304_TwinRouterBench_arxiv-v5.pdf)）。 |
| [Benchmarks as Software](https://arxiv.org/abs/2611.08417v1) | 2026-11 / arXiv v1 | Terminal-Bench 2.0 任务与预算 | 以任务资料、执行轨迹、参考解和人工评议分析任务缺陷，再比较 2.0 与 2.1 | **RQ1 评价依据**：论文报告 89 题中 28 题存在问题；19 个配置的两版排名相关系数 0.958，单项变化最多 12 个百分点。失败分析排除约 27% 上游运行；不同时间预算会改变比较。现有实验保留 2.0 版本和原结果。共享库 `L0378/v01`（88/S；[PDF](https://github.com/sxyq/Project-Code-Generation/blob/42be3ccaf0d3a17ff94da554c9c262fd4137d51e/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0378_Benchmarks_as_Software_arxiv-v1.pdf)）。 |
| [Terminal-Bench](https://proceedings.iclr.cc/paper_files/paper/2026/hash/444a3737adaee10d86ad2ef5f74468e6-Abstract-Conference.html) | 2026-04 / ICLR 2026 | 89 项多领域终端任务 | 容器任务与参考解，使用独立程序评定最终状态；Harbor 支持多种智能体框架 | **现有实验基准原文**：任务还包括系统管理与科学计算；比较结果需记录任务版本、模型与框架。论文正文与附表的模型、任务数量表述有差异。共享库 `L0381/v01`（96/S；[正式 PDF](https://github.com/sxyq/Project-Code-Generation/blob/a2368d07f6440bdd0b8e3d93d9084060bcf559bc/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0381_Terminal_Bench_ICLR2026.pdf)）。 |
| [Long-Horizon-Terminal-Bench 2.0](https://arxiv.org/abs/2610.14146v1) | 2026-10 / arXiv v1 | 长程终端任务的持续进度 | 77 项任务、3 小时时间预算，每 30 分钟记录验证结果；重建任务使用分级分数 | **评价补充**：论文在 1143 次运行的时间分析中报告 189 次达到阈值，其中 42% 在一小时后；估算费用按公开价格计算且未计缓存折扣。它与现有 Terminal-Bench 2.0 是不同基准，论文内部任务分组数字不一致。共享库 `L0379/v01`（80/A；[PDF](https://github.com/sxyq/Project-Code-Generation/blob/c31ae8d71ca119a53d6bbd2daf0fded1a71a4c50/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0379_Long_Horizon_Terminal_Bench_2_arxiv-v1.pdf)）。 |
| [Beyond Leaderboard Ranks](https://arxiv.org/abs/2611.21515v1) | 2026-11 / arXiv v1 | 预算约束下选择完整代码 Agent 配置 | 对共同任务配对比较，按 token、缓存读写和统一价格重建 API 成本；在历史矩阵上回放评测预算 | **费用和统计依据**：代码修复结果使用 SWE-bench Mini 的 34 个配置、48 个共同任务；标准化费用不是历史实付。逐轮淘汰达到 Q=0.80 所用 6.55% 预算依赖事先知道各任务费用，未知费用时优势缩小。共享库 `L0380/v01`（87/S；[PDF](https://github.com/sxyq/Project-Code-Generation/blob/3d399d40647cd18be15a478d3290d5f74d6cd056/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0380_Beyond_Leaderboard_Ranks_arxiv-v1.pdf)）。 |
| [Route-to-Reason](https://arxiv.org/abs/2505.19435) | 2025-05 / WWW 2026 | 推理任务 | 联合选模型×推理策略，预测 token 成本代理 | 与“模型×推理档位”直接相关；非 API reasoning.effort，无整任务美元 |
| [VISTA: An End-to-End Benchmark for Visual Spec-to-Web-App Coding Agents](https://arxiv.org/abs/2605.26144) | 2026-09 / arXiv v4 | Figma 规格驱动的 Web/Android 全栈应用交付 | 18 个应用、14 种模型—Harness 配置；用组件定位×行为计分并记录每任务非缓存 tokens | **成品评价相邻基准，非路由方法**：可比较交互交付与模型配置；不评价编码前架构、文件规划或动态路由。作者仓库与数据卡仍呈 v3 Web-only 范围。共享库 `L0028/v02`（79/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/b5e0f3f7e852589a8b6c85c623ea5cfd31cc749e/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0028_VISTA_arxiv-v4.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/b5e0f3f7e852589a8b6c85c623ea5cfd31cc749e/论文与汇报/参考文献/证据与笔记/L0028.md)）。 |
| [BackendForge: Benchmarking Agentic End-to-End Code Generation with Backend Services](https://arxiv.org/abs/2607.11042) | 2026-07 / arXiv v1 | 规格与 OpenAPI 契约约束的 Python 后端服务生成 | 56 个任务、7,890 项基础与共演化测试；GPT-5.5 全通过率 55.4%→28.6% | **生成后交付评价相邻基准，非架构/路由方法**：可用于后端行为测试与模型配置比较；不评价编码前架构、文件规划或动态路由。共享库 `L0029/v01`（76/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/b5e0f3f7e852589a8b6c85c623ea5cfd31cc749e/论文与汇报/参考文献/PDF/A_高贡献/阶段二构建/L0029_BackendForge_arxiv-v1.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/b5e0f3f7e852589a8b6c85c623ea5cfd31cc749e/论文与汇报/参考文献/证据与笔记/L0029.md)）。 |
| [FEA-Bench: A Benchmark for Evaluating Repository-Level Code Generation for Feature Implementation](https://aclanthology.org/2025.acl-long.839/) | 2025-07 / ACL 2025 Long Papers | 已有 Python 仓库中的增量特性实现 | 83 个仓库、1,401 项任务；比较 Oracle/BM25 检索、Natural/Patch 编辑及全单测通过率 | **repo-level 增量实现评价基准，非架构或路由方法**：DeepSeek-R1 在 Oracle+Detailed 下 9.92%，BM25 27K+Detailed 下 10.49%；有官方 MIT 实现，完整任务需从 GitHub 重建。共享库 `L0030/v01`（76/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/b5e0f3f7e852589a8b6c85c623ea5cfd31cc749e/论文与汇报/参考文献/PDF/A_高贡献/阶段二构建/L0030_FEABench_arxiv-v2.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/b5e0f3f7e852589a8b6c85c623ea5cfd31cc749e/论文与汇报/参考文献/证据与笔记/L0030.md)）。 |
| [ProjDevBench: Benchmarking AI Coding Agents on End-to-End Project Development](https://arxiv.org/abs/2602.01655) | 2026-02 / arXiv v2 | 从高层需求创建与补全可执行项目 | 20 项、8 类任务；OJ 与 LLM 代码审查按 80:20 汇总；总体接纳率 27.38% | **端到端项目交付基准，非结构化架构/文件规划或路由方法**：任务以 C++ 为主，未单独评价架构关系或编码前规划；MIT 实现，执行依赖 ACMOJ、GitHub 与模型令牌。共享库 `L0031/v01`（85/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/bc9d85d85ecb8cb5bb26525a536219cae8d22533/论文与汇报/参考文献/PDF/A_高贡献/阶段二构建/L0031_ProjDevBench_arxiv-v2.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/bc9d85d85ecb8cb5bb26525a536219cae8d22533/论文与汇报/参考文献/证据与笔记/L0031.md)）。 |
| [NL2Repo-Bench: Towards Long-Horizon Repository Generation Evaluation of Coding Agents](https://proceedings.mlr.press/v306/ding26j.html) | 2026 / ICML 2026, PMLR 306 | 从自然语言规格与空工作区生成 Python 仓库 | 104 项、9 类任务；按原仓库 pytest 通过率评分；Claude-Sonnet-4.5（Claude Code）平均 40.2%，单次全库通过最多 5 项 | 长程完整仓库构建及测试基准；需求规格仍含目录、API 与实现节点，论文未单独评分架构关系或文件规划。公开任务与代码；复现需 Docker 和模型服务。共享库 `L0032/v02`（90/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/e880017e69aca6745770b1a8f53625f5a9460d86/论文与汇报/参考文献/PDF/A_高贡献/阶段二构建/L0032_NL2RepoBench_ICML2026.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/e880017e69aca6745770b1a8f53625f5a9460d86/论文与汇报/参考文献/证据与笔记/L0032.md)）。 |
| [SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?](https://arxiv.org/abs/2509.16941) | 2025-09 / arXiv v2 | 既有仓库中的长程、多文件问题修复 | 论文共 1,865 题、41 个仓库；公开集 731 题；Claude Sonnet 4.5 成功率 43.6%；任务提供 requirements 和适用时的 interface | **长程仓库修复与任务上下文基准，非从零项目构建、架构关系生成或路由方法**：公开集使用人工核验测试，论文另做轨迹失败分类；商业与留出集不开放。作者当前公开数据 v2 为 642 题。共享库 `L0033/v02`（76/A；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/fc580576d61ed5f391b274a1c460fd8ca3822a1f/论文与汇报/参考文献/PDF/A_高贡献/阶段二构建/L0033_SWE-Bench-Pro_arxiv-v2.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/fc580576d61ed5f391b274a1c460fd8ca3822a1f/论文与汇报/参考文献/证据与笔记/L0033.md)）。 |
| [Agentic Program Repair From Test Failures at Scale: A Neuro-Symbolic Approach With Static Analysis and Test Execution Feedback](https://doi.org/10.1109/tse.2026.3696849) | 2026-08 / IEEE TSE 52(8):2446–2462；证据版 arXiv v1 | Meta 内部既有仓库测试失败修复 | 两个单体仓库、15 种语言、123 个真实失败任务；组合反馈 SR@1 为 42.3%，已评审补丁合入率 31.5% | **执行反馈相邻证据，非模型路由方法**：基准、70B 模型和生产流程为 Meta 内部资源；不研究模型或推理档位选择。共享库 `L0035/v01`（74/A；[固定 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c28c70ef99deaf5e482fd5a0526dc5c621e37cf8/论文与汇报/参考文献/PDF/A_高贡献/阶段二构建/L0035_Agentic_Program_Repair_arxiv-v1.pdf)；[证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/c28c70ef99deaf5e482fd5a0526dc5c621e37cf8/论文与汇报/参考文献/证据与笔记/L0035.md)）。 |

## 三、多 Agent 编排与模型分配

| 论文 | 时间 / 来源 | 研究对象 | 核心做法 | 与你的方案的关系 |
|---|---|---|---|---|
| [MASS: Multi-Agent System Search](https://arxiv.org/abs/2502.02533) | 2025-02 / ICLR 2026 | 多 Agent 结构搜索 | 搜索提示词、构建块和工作流连接方式 | 适合作为“结构固定、模型选择未纳入”的编排参照；你的主线可以暂时脱离结构搜索，专注在线路由 |
| [NOMA: Multi-Agent System Optimization](https://arxiv.org/abs/2512.11001) | 2025-12 / arXiv | Agent 系统联合优化 | 联合考虑拓扑、模型和执行引擎 | 说明模型分配已进入部分编排工作；你的差异应放在运行时任务级成本预测与动态选择 |
| [AgentOpt](https://arxiv.org/abs/2604.06296) | 2026-04 / arXiv | 固定角色的模型池选择 | 为不同 Agent 角色选择模型，比较成本和任务效果 | 与模型分配相邻，但更偏静态角色配置；你的问题是同一任务执行过程中如何按预期完成成本动态选择 |
| [EvoMAS](https://arxiv.org/abs/2602.06511) | 2026-02 / arXiv | 多 Agent 配置进化 | 在结构化配置中搜索 backbone、角色和协作方式 | 适合作为离线模型分配参照；没有直接回答在线任务级成本反转 |

## 四、KV 缓存与服务系统背景

| 论文 / 系统 | 时间 / 来源 | 研究对象 | 核心做法 | 与你的方案的关系 |
|---|---|---|---|---|
| [LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference](https://arxiv.org/abs/2510.09665) | 2025-10 / arXiv | KV 缓存层 | 在推理引擎之外管理 KV 缓存的存储、复用和移动 | 提供缓存复用基础设施；不负责模型选择 |
| [Mooncake: Trading More Storage for Less Computation](https://www.usenix.org/conference/fast25/presentation/qin) | 2025 / FAST 2025 | KV-centric 服务架构 | 以分布式 KV 存储换取更少的重复计算 | 支撑长上下文服务与缓存复用；你的方案可把它作为缓存可观测实验底座 |
| [KVFlow: Efficient Prefix Caching for Large Language Model Serving](https://arxiv.org/abs/2507.07400) | 2025-07 / arXiv | 前缀缓存调度 | 管理请求与缓存块的调度关系，提高复用率和服务效率 | 解决缓存生命周期与调度问题；不回答缓存状态如何改变模型选择 |
| [TokenDance: Unified KV Cache Management for Multi-Agent Workflows](https://arxiv.org/abs/2604.03143) | 2026-04 / arXiv | 多 Agent 缓存生命周期 | 面向多 Agent 工作流进行 KV 缓存保存、传输和复用 | 与你的补充场景有关；关注缓存管理，不以任务级成功成本为核心目标 |
| [Session-Aware Agentic Routing (SAAR)](https://vllm.ai/blog/2026-06-02-session-aware-agentic-routing) | 2026-06 / vLLM 工程报告 | 长程 Agent 会话级连续性 | 跟踪会话路由状态；工具循环和不可迁移 Provider 状态期间锁定模型，在安全边界重新选择并估价前缀缓存切换 | 已覆盖工具循环安全切换边界、会话记忆和 prefix-cache-aware 计价；其核心是服务连续性，不等同于 ModelRouter 的任务成功—完整费用实验 |
| [CacheGen: KV Cache Compression and Streaming](https://arxiv.org/) | 2024 / 论文条目待补 | KV 压缩与传输 | 压缩并流式传送 KV 状态，降低移动开销 | 可用于估计切换和缓存准备费用；当前本地材料未保留完整出处，正式引用前需补全 |

## 五、对你的论文定位的直接启示

| 维度 | 目前最稳妥的表述 |
|---|---|
| 核心问题 | 单次价格、单步质量和最终完成成本可能出现排序差异，长程 Agent 任务尤其明显 |
| 方法 | 预测候选模型/推理档位的成功概率、调用轨迹长度和实际费用，再进行任务级路由 |
| 关键机制 | 成本反转：标价更高的模型可能凭借更高成功率或更短轨迹降低每个已解决任务的平均费用 |
| 与华为论文的边界 | 华为工作关注模型、执行位置和 KV 缓存动作的系统联合；你的主线关注任务完成成本的动态模型选择。缓存可以作为条件变量或补充实验，不宜继续承担全部论文主张 |
| 需要避免的表述 | 在未完成系统检索前，不宜直接写“首篇”“完全没人做过”；应写成限定范围的差异，并逐项给出实验依据 |

## 《Whose turn is it?》arXiv v1 正文证据

作者在每个用户请求开始前选定模型，由该模型完成该轮的模型调用与工具循环；策略为零样本二候选比较。候选差异包括模型规模、Provider，以及同一 Opus 模型的 high/low effort。会话状态含先前请求、Agent 回复、工具调用与观察、错误和既有路由决定。

SheetCopilot 上，在 cheap-turn 比例相近时，使用历史的策略通过率为 28.3%，无历史为 25.0%；112 个 SheetCopilot 案例平均 2.88 个用户轮次，SpreadsheetBench 2 的 221 条工作流平均 4.76 轮。Haiku 相对 Sol 的每任务费用优势在两个不同 benchmark 中分别为 6.8× 和 3.2×，不能将两项差异解释为单一轨迹长度的因果效应。

论文按 Provider prompt-cache 输入计费分析切换成本；指定价格与调用假设下，Sol→Luna/Haiku 降级切换的收支平衡约为 1.25 次后续调用。该价格推导不是跨模型物理 KV 共享证据；附录执行费用表另注明未计路由器调用费。实验为表格 Agent 用户轮次决策，不是软件工程 Agent 每次生成前路由的任务成功率或完整 Episode 费用结果。

## MTRouter ACL 2026 正文证据

论文把一个 turn 定义为一次被选模型调用、解析动作并取得下一观察；因此它是模型调用级决策，不是《Whose turn?》覆盖完整模型/工具循环的用户轮次。其方法在固定 episode 费用预算和步数上限内，根据离线交互轨迹训练 history–model outcome estimator，并按预测终局表现逐 turn 选择六模型之一；错误按严重度与轨迹进度加入训练目标。历史由冻结 Qwen3-Embedding-0.6B 编码，模型侧使用价格、上下文等元数据和可学习残差；模型池覆盖约 20 倍价格跨度，单 episode 上限 `$2`。

ScienceWorld test 的平均分为 53.8±3.2，GPT-5 为 48.4±2.1；整组评测费用为 `$5.7` 与 `$13.9`。HLE test 准确率为 26.0±2.3% 与 25.1±1.6%，整组费用为 `$35.0` 与 `$61.8`。作者还报告 ScienceWorld/HLE OOD 费用分别下降 65.8%/52.3%。结果来自每项三次运行；Table 3 费用是评测集累计值，不是单任务费用或供应商实收。Figures 3–5 显示成功轨迹中切换次数较少、错误后较少立即切换以及任务阶段相关的模型使用；Table 4 移除路由历史后结果下降，但生成模型仍收到完整对话历史。

论文限制包括离线训练、采集成本高、ScienceWorld/HLE 最长 50/30 turns。作者讨论频繁切换可能损失 prompt cache，但没有独立测量缓存命中、切换的真实开销或物理 KV 跨模型复用。该文已明确覆盖长程 Agent 的逐调用模型路由和质量—费用权衡；ModelRouter 的研究边界须落在原生 Effort 联合动作及真实代码任务证据，且不得把本论文结果外推为编码 Agent 实验。

## Budget-Aware Agentic Routing arXiv v1 正文证据

§3 以交互历史、既有动作和工具结果定义逐步状态，每一步在 cost-efficient small 与 high-capability large 间选择；软预算优化成功率—累计轨迹成本，硬预算限制每个任务的总成本（PDF pp.3–4）。§4 先用 always-small/large 五次运行分为 Easy/Hard/Intractable，再用 20 档大模型调用概率采样 Hard 任务的成功轨迹，选最低成本轨迹作 BoSFT；BoPO 用边界奖励与参考轨迹优势进行在线优化；BCD 在越限时屏蔽 large（PDF pp.4–5）。

实验用 Qwen2.5-1.5B 路由器在 GPT-4.1 mini/GPT-4.1 间逐步选模，含 SciWorld、ALFWorld 与 AppWorld 三个环境；AppWorld 为主要交互式编码环境，105/168 train/test、40 步上限。三随机种子和超参见 Appendix D；Figures 1–5、Table 1 及 Table 3 已对照原文（PDF pp.6–8、11–16）。

结果已占据“Agent 内逐步模型路由 + per-task 预算”方向，不能将逐步选模作为本文首创。论文的预算动作为二元 Model，没有原生 Effort 或 KV 动作；费用依公开价且不含路由器调用，延迟为吞吐估算；作者称代码将在录用后发布，当前没有可确认的仓库、commit、许可证或本地适配。统一记录为 `L0306/v01`（90/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c019ef0479c214cd1f1fa10dd7fb1e1cffaff6af/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0306_BAAR_arxiv-v1.pdf)；[arXiv v1 PDF](https://arxiv.org/pdf/2602.21227v1)）。

## Prompt-Induced Waste in Coding Agents arXiv v6 正文证据

论文对 24 个确定性编码任务、6 个开放模型和 Sonnet 5、18 种 prompt 变体开展 4,644 次有效核心实验，并以盲标注分析执行轨迹。多方法提示在六个开放模型上提高 reasoning 使用量 2.4–7.4 倍，却未带来可信成功率增益；Claude Code 的固定前缀成本是 PI.DEV 的 12–15 倍，单位成功费用差距为 5–30 倍，且同一 effort 控制器的结果随 Harness 改变。附录 N 的 25 题硬任务中，Opus 5 low/high/xhigh 的每成功任务费用为 $0.75/$1.89/$3.62，Sonnet 5 为 $1.76/$2.32/$3.00；xhigh 与 low 的差异经多重比较调整后不显著。

论文 §8 的自适应控制器只是后续提案，本文没有评估路由；主数据集仅 24 个任务且每题不超过 4 个文件。该工作已提供 effort、Harness 与任务级费用的实证边界，不能将这些变量或“effort 对不同任务的收益不同”表述为新发现；它也没有覆盖 admission 前的候选模型×effort 预测与选择。共享库 `L0355/v01`（93/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c9d66f777987cf574415b20725ddd221b2ffbe0e/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0355_Prompt-Induced_Waste_arxiv-v6.pdf)；[arXiv v6](https://arxiv.org/abs/2608.01347v6)）。

## Agent-as-a-Router arXiv v3 正文证据

论文的 C-A-F 在连续到达的任务之间累积“所选模型—验证结果—参考费用”；下一任务能看到之前已完成任务的结果。ACRouter 的 Orchestrator 结合微调 Qwen3.5-0.8B、DimensionBest 先验和 top-10 kNN，Verifier 汇总 AST、沙箱、题内测试及规则信号，Memory 以任务向量检索并限制 FIFO 20K 项（pp.4–6、15–16；Figures 1–2）。这与 MTRouter 的同一 Agent episode 内逐次 model call 选择、以及 WhoseTurn 的整用户轮次选择属于不同决策单位。

CodeRouterBench 报告 9 个单轮编码维度和 176 个 OOD Agent 编程任务；ID 由 7,080 个 probing 和 2,919 个 held-out task 组成，OOD 使用 Docker、mini-swe-agent 与 SWE-bench harness，限制 40 步（pp.7–9、17；Figure 3）。报告中总量 10,111 与分组和 10,175 不一致。Table 3 的 ACRouter ID 结果为 49.98%/205.5 regret/3.79 Perf/$，OOD 为 62.50%/17.0/1.18；附录同时报告同一 OOD 集上的 GPT-5.4 更新单模型 75% resolved（pp.9–11、27–28；Figures 5–6、Tables 3、13–14）。

成本按公开 API 单价与 token 使用量估算；自托管路由器按 H100 吞吐折算。作者说明 Provider cache hit 未观测、成本仅作相对参考，OOD 限 40 步（pp.11、18–19）。论文与代码均列为直接相关研究，但报告的任务流结果不能当成本项目同任务内每次请求的 Model×Native Effort 评测。统一题录和原文证据见共享库 `L0354/v01`（91/S；[arXiv v3](https://arxiv.org/abs/2606.22902v3)）。

## Scrouting arXiv v2 正文证据

§4（PDF p.4）中 SuperScout-7B 先浏览仓库、产出结构化 handoff；沙箱重放复现声明并移除未通过内容，然后 résumé router 从四个 fixer 中选择模型。路由器按便宜到昂贵的顺序，以任务文本和 searcher 隐状态估计成功率，阈值为 0.30。

主实验为 SWE-bench Pro Python 全部 266 题、3 个仓库。Table IV（p.7）中 SuperScout 为 159/266、59.77%、总成本 $0.137/task 与 $0.230/solve；Claude Opus 4.6 单独运行 158/266、59.40%、$0.757/task 与 $1.274/solve。SuperScout 的系统成本包括 searcher 和验证基础设施，solo 行只有 fixer API 费用。固定 Kimi K2.5 并使用同一 handoff 的 no-router 臂为 159/266、$0.227/solve；路由实际把 263/266 题发给 Kimi，未增加解题数。

§8（pp.9、14）99 个配对校准任务的各 fixer 增减均未达统计显著。只用任务文本的校准成本节省为 30.5%，加入 searcher 隐状态为 34.3%，但二者差异仅 3/5 折稳定；加入 handoff 文本后降为 8.0% 和 9.4%。§9（p.10）指出完整系统仅测一个 Python 基准子集、涵盖三个仓库，缺少其他基准复现；供应商标价随时间变化，路由和 solo 成本口径不同。该文实证支持仓库 scout 与 handoff 的系统价值，但不能把收益归于路由决策本身，也未评价同一 Agent 的逐生成路由或 Native Effort。

代码仓库 `TransformerOptimus/superscout` 的当前 main（2026-12-03）为 `af038e15f5ba7eabe9fcdd1ec683b368b1d4bd13`；代码许可 Apache-2.0，数据许可 CC-BY-4.0。仓库公开主实验 receipts、router spec 和 266 条轨迹；Figure 4 解码实验与 Figure 5 多语言实验材料未包含在仓库，模型/训练语料/路由特征另置 Hugging Face。本地 ModelRouter 执行链中未找到 SuperScout 适配。题录、原文和复现来源分别记录于共享库 `L0370/v01`、[单篇证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/6d500f6b7a/论文与汇报/参考文献/证据与笔记/L0370.md)与上游仓库。

## Handoff Curves arXiv v1 正文证据

§3.1–3.4（PDF pp.3–6）把任务在每个已采集步点切给接收模型并永久完成，逐点测量终局成功与计费费用；initial selection 在 k=0 选模型后保持，later handoff 使用同一预测器，并至多再切换一次。效用为任务成功率与绝对美元/任务成本的 λ 加权；路由器计算费用不计入。每个 cell 有两次独立完整运行，路由决策的观测前缀与实际计分 cell 分开，作者明确该映射假设。

自采数据共 34,204 次执行、17,102 个 handoff/solo cells，涵盖 Qwen3 8B、Qwen3.5 35B-A3B、397B-A17B。主对照固定 35B 起始，在 BFCL 与 MultiWOZ 上 direct router 的 later handoff 均未建立 utility 改善；BFCL 在若干 λ 下增加成本。模型表现差异筛选使数据不是完整基准的代表性样本；MultiWOZ 只测状态追踪，BFCL 使用论文自定义的终局状态标准。Figure 2、Table 7 给出35B全权重主对照；Figure 4、Table 6 还显示不同起始模型并非全负，8B/BFCL λ=1 的 later handoff 增加4.7个百分点，但相关47题的立即切换成功率更高。

论文主要数据来自工具使用、零售与对话状态任务，不属于 Coding Agent 运行。TwinRouterBench 静态轨道含40个 SWE-bench Verified 实例但按 benchmark tier 标签评分；单独的 [held-out-100 运行数据包](https://huggingface.co/datasets/danmts/jiuwen-router-twinrouterbench-heldout100)记录动态 SWE-bench Verified 运行79/100、总 router cost $59.121、penalty-inclusive bill $71.721，包含逐题结果与逐步 trace。该包并非论文承诺公开的34,204次 handoff curve 源数据，页面也未列单独的数据许可；重算说明指向 TwinRouterBench scorer commit `31bcac576fcf2b80794db2d0ed1c27f26929ebd2`。

论文的主要增益来自监督标签：单调投影使同等成本下成功率提高0.2–4.1个百分点；TwinRouterBench 全静态集 forward targets 使 TrajPass 提高7.8点、CostSave提高6.3点。缓存成本只按 Provider prompt-cache 折扣记账，切换到另一模型后不再享有该折扣；未测物理 KV 跨模型复用。论文页面未列作者代码仓库或本地 adapter；arXiv-issued DOI 的 DataCite 登记仍标为 pending。共享库 `L0371/v01`（85/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/97ce1a35bc49c1caceb7c5586681f3ae1d30fefc/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0371_Handoff_Curves_arxiv-v1.pdf)；[完整证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/97ce1a35bc49c1caceb7c5586681f3ae1d30fefc/论文与汇报/参考文献/证据与笔记/L0371.md)）。

## Harness-Native Agentic Routing arXiv v1 正文证据

§3.1–3.3（PDF pp.5–11；Figures 1–2）把路由定义为每个 harness step 的单模型或互补模型组选择，状态含当前观测、上下文、工具记录、恢复及验证信息；费用与任务终局损失共同构成目标。§3.5（p.13）把预测、动作、执行轨迹、验证、终局、费用及时延分列入 arena record。LightGBM 是公开的冷启动策略；后续 router-model 迭代、倾向校正与多代数据闭环主要是报告的系统路线。

单模型结果中，DRACO 同一 OpenSquilla harness 的路由为 52.33 分/$0.3729，固定 Opus 4.8 为 52.36/$0.6559；PinchBench 同一 harness 的路由 93.14/$0.0204，固定 Opus 4.8 为 94.33/$0.1649，不能把与 OpenClaw 的跨 harness 对照当成同设置质量持平。多模型 DRACO 的 60.82/$0.3766 高于 Fable 5 的 59.80/$1.2122，但其覆盖为 100/100，Fable 为94/100；Tables 3–6 的 proposer 组预先固定。动态组装仅在 Table 7 展示，diversity-heavy 为60.31/$0.3172、99/100覆盖，control为59.18/$0.3249、100/100。

§4（pp.13–19）只报告聚合操作点；route-level 分析列为后续工作，正文未给置信区间、显著性或重复方案。DRACO、PinchBench 与案例不是软件项目生成任务；文章不研究原生 Effort，也未评估物理 KV 复用。arXiv 链接的 [OpenSquilla 仓库](https://github.com/TokenRhythm/opensquilla) 当前 LICENSE 为 Apache-2.0，main commit `96ad3e4017253f3791f343b508b886942e877e8d`（2026-12-03），论文未固定实验代码 commit；arena corpus 与高准确率路由模型未公开。共享库 `L0372/v01`（87/S；[固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/55fa4fb5a897b722264209a4a8fc9372420f728f/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0372_Agentic_Routing_arxiv-v1.pdf)；[单篇证据笔记](https://github.com/sxyq/Project-Code-Generation/blob/55fa4fb5a897b722264209a4a8fc9372420f728f/论文与汇报/参考文献/证据与笔记/L0372.md)）。本地 `our-project/code/src/modelrouter` 未找到 OpenSquilla adapter。

## 华为论文的本地证据

- 本地 PDF：[unified-ai-gateway.pdf](papers/unified-ai-gateway.pdf)
- 本地文本抽取：[unified-ai-gateway.txt](papers/unified-ai-gateway.txt)
- 论文明确描述 Global Control Plane 在请求时联合选择目标模型、执行位置和 KV 缓存动作。
- 论文的实验是八类工作负载上的解析仿真，报告 TTFT 加速约 1.25×–13.28×、输入成本收益约 1.20×–6.16×；这些数字反映其设定下的模型结果，不等同于真实在线路由器的实测收益。
- 论文把缓存命中、跨模型映射、传输、压缩、边缘 prefill 和目标侧重新 prefill 纳入候选路径；任务级“预计轨迹数 × 单次费用 × 成功概率”不在其核心公式中。
