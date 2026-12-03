# 开源实现证据

以下判断区分已拉取的 Git 仓库与官方页面证据。许可证是代码仓库的证据，不代表论文数据、模型权重或供应商服务可以按同一条件使用。

| 项目 | 官方仓库 | 许可证证据 | 入口与可复用代码 | 当前判断 |
|---|---|---|---|---|
| Agent-as-a-Router / ACRouter | [LanceZPF/agent-as-a-router](https://github.com/LanceZPF/agent-as-a-router) | [`pyproject.toml`](https://github.com/LanceZPF/agent-as-a-router/blob/main/pyproject.toml) 声明 MIT；commit 未取得 | README 列出 `scripts/run_id.py`、`scripts/run_acrouter_ood176.py`、`scripts/run_baselines_ood176.py` 和 CodeRouterBench 数据 | 官方索引快照显示 OOD176 离线重放；其 README 示例结果与 arXiv v3 不同。本地未发现 ACRouter 实现或适配，不记为复现结果 |
| BAAR / L0306 | [统一库固定 v2 PDF](https://github.com/sxyq/Project-Code-Generation/blob/c019ef0479c214cd1f1fa10dd7fb1e1cffaff6af/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0306_BAAR_arxiv-v1.pdf)；[arXiv v1](https://arxiv.org/abs/2602.21227v1)；未列代码仓库 | Appendix D 称代码将在论文录用后发布；当前无可核实仓库、commit 或许可证 | Qwen2.5-1.5B router、BoSFT/BoPO、BCD 的论文方法与超参；无官方实现入口 | 论文实证按原文引用；本地没有可对应的 BAAR 适配，不能作为复现结果 |
| Prompt-Induced Waste / L0355 | 论文引用 `PointFiveLabs/prompt-efficiency-benchmark`；未找到该精确仓库。作者关联公开仓库：[sarelWeinberger/prompt_efficiency](https://github.com/sarelWeinberger/prompt_efficiency) | 当前根目录 `LICENSE` 与 `LICENSE.md` 均未找到；许可证未知 | `main` 最新可见 commit [`056a7b6`](https://github.com/sarelWeinberger/prompt_efficiency/commit/056a7b6a080fc5c4086a8c7db0e2cd2080952f58)（2026-08-22）；README 报告 4,400 runs，与 arXiv v6 的 4,644 核心有效 runs 不同 | 本地未发现 L0355 适配；仓库实验计数与论文版本口径不一致，未据此称作复现 |
| Agent Token Consumption / L0353 | 作者项目页链接公开仓库：[LongjuBai/agent_token_consumption_analysis](https://github.com/LongjuBai/agent_token_consumption_analysis) | 仓库未提供可见许可证文件；GitHub license endpoint 返回 404，代码许可未知 | `main` commit [`335ecf2`](https://github.com/LongjuBai/agent_token_consumption_analysis/commit/335ecf2a29607bbfe8b13708f10b7b9091bcba45)；README 说明仓库提供分析脚本与模板、不跟踪生成的 CSV/PNG | 共享库 `L0353/v01` 保留 arXiv v3 阅读 PDF；本地没有此仓库适配或运行结果 |
| Cost-Inefficient Behaviors / L0360 | arXiv v3 提供匿名仓库链接：[4open.science](https://anonymous.4open.science/r/coding-agent-cost-study-4B4A) | 当前可访问页面未显示可核实的 commit 或许可证信息；许可未知 | 页面未提供可读源码清单或版本信息；本地没有适配实现 | 仅引用论文全文证据；不声称已核实公开代码版本、许可或复现状态 |
| MTRouter | [ZhangYiqun018/MTRouter](https://github.com/ZhangYiqun018/MTRouter) | [`LICENSE.md`](https://github.com/ZhangYiqun018/MTRouter/blob/main/LICENSE.md)，MIT | `scripts/train_q_function.py`、`scripts/train_per_model_xgboost.py`、`scripts/collect_data.py`、`tests/` | 最适合拿来做 Agent 采集和预测器对照；逐 turn 选择需要改成 admission 模式 |
| BEST-Route / HybridLLM | [microsoft/best-route-llm](https://github.com/microsoft/best-route-llm) | [`LICENSE.md`](https://github.com/microsoft/best-route-llm/blob/main/LICENSE.md)，MIT | `train_router.py`、`hybrid_llm/` | 可复用模型与 test-time compute 联合选择；任务轨迹字段需要自行增加 |
| TwinRouterBench | [CommonstackAI/TwinRouterBench](https://github.com/CommonstackAI/TwinRouterBench) | [`LICENSE`](https://github.com/CommonstackAI/TwinRouterBench/blob/main/LICENSE)，Apache-2.0 | `swerouter/router.py`、`swerouter/usage.py`、`swerouter/trace_cost_audit.py`、`main/pricing.py` | 最适合复用费用、缓存和动态评测接口 |
| AgentOpt | [AgentOptimizer/agentopt](https://github.com/AgentOptimizer/agentopt) | [`LICENSE`](https://github.com/AgentOptimizer/agentopt/blob/main/LICENSE)，Apache-2.0 | `src/agentopt/model_selection/`、调用记录与 provider 测试 | 最适合参考客户端拦截、价格表和调用记录 |
| vLLM Semantic Router | [vllm-project/semantic-router](https://github.com/vllm-project/semantic-router) | [`LICENSE`](https://github.com/vllm-project/semantic-router/blob/main/LICENSE)，Apache-2.0 | `bench/agentic_routing_live_benchmark.py`、`bench/cache_token_probe.py` | 最适合参考生产代理、会话连续性和缓存可观测性 |
| RouterBench | [withmartian/routerbench](https://github.com/withmartian/routerbench) | [`LICENSE`](https://github.com/withmartian/routerbench/blob/main/LICENSE)，MIT | `routers/abstract_router.py`、`routers/mlp_router.py`、`evaluation/AIQ.py` | 适合单请求路由与费用—效果曲线对照 |
| LLMRouterBench | [ynulihao/LLMRouterBench](https://github.com/ynulihao/LLMRouterBench) | [`LICENSE`](https://github.com/ynulihao/LLMRouterBench/blob/main/LICENSE)，MIT | `data_collector/`、`evaluation/`、`baselines/` | 适合数据采集与统一评价参考，主要面向 query 路由 |
| LangGraph | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | [`LICENSE`](https://github.com/langchain-ai/langgraph/blob/main/LICENSE)，MIT | 状态化执行图、工具节点和持久化接口 | 作为可选执行层，不承担路由算法 |

## 需要特别标出的缺口

- CASTER PDF 没有找到随论文给出的可确认代码仓库，因此不能把 CASTER 声称为可复用实现。
- `inphotoo/earlyeval` 的当前 README 题目是 RouterBench，内容与 EarlyEval 论文不一致；本地没有把它列为 EarlyEval 的官方代码。
- Route-to-Reason 的 README 提供了代码仓库，但本轮没有发现许可证文件，因此商用整合前需要单独确认许可。
- Agent-as-a-Router 的 GitHub 搜索索引可读到 `README.md` 与 `pyproject.toml`，但本轮 GitHub API 返回 404，未取得远端 commit；本地 `git ls-remote` 也因当前认证配置未连通。索引中的 README 示例 ID 指标为 `50.14/202.0/$22.31`、OOD 为 `73.30/15.9/$86.72`，与 arXiv v3 表 3/13 的 `49.98/205.5/$13.21`、`62.50/17.0/$52.97` 不同；两者版本对应关系未知，本文数字仅以 arXiv v3 为准。
- 论文 PDF 与代码仓库的版本日期可能不同；复现实验要记录 commit、模型版本、价格版本和运行配置。
