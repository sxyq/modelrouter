# External Router Methods Paper Citations and Upstream Lineage

This directory records external routing papers, upstream repository versions/licenses, and the distinct local integration status used to interpret ModelRouter research and baselines.

---

## 1. RouteLLM (LMSYS / UC Berkeley)

- **Paper Title**: RouteLLM: Learning to Route LLMs with Preference Data
- **Authors**: Isaac Ong, Amjad Almahairi, Vincent Wu, Wei-Lin Chiang, Tianhao Wu, Joseph E. Gonzalez, M Waleed Kadous, Ion Stoica
- **Publication**: ICLR 2025, pp. 34433–34448; published 2025-05
- **Official Paper**: [ICLR page](https://proceedings.iclr.cc/paper_files/paper/2025/hash/5503a7c69d48a2f86fc00b3dc09de686-Abstract-Conference.html) · [ICLR PDF](https://github.com/sxyq/Project-Code-Generation/blob/c64f6103beae75e905c16f1d5f3c73a6047dfa69/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0369_RouteLLM_ICLR-2025.pdf)
- **Title Variant**: The official PDF uses “with Preference Data”; the ICLR page metadata uses “from Preference Data”. The citation follows the PDF title.
- **Preprint**: [arXiv:2406.18665](https://arxiv.org/abs/2406.18665); its v4 body text matches the ICLR PDF on pp.2–16, while p.1 retains the preprint footer.
- **Upstream Repository**: https://github.com/lm-sys/RouteLLM
- **Upstream Git SHA**: `0b64fdafe049e596a3f5657c219329f24af24198`
- **Upstream License**: Apache-2.0 (`external/router_methods/RouteLLM/LICENSE`); this is code licensing, separate from the paper.
- **Local Upstream Checkout**: `external/router_methods/RouteLLM/`
- **Algorithm Description**:
  The paper defines binary query-level routing between one strong and one weak model. A preference predictor estimates $P(\mathrm{wins}\mid q)$; threshold $\alpha$ chooses one model for that query. It evaluates the quality/cost curve using CPT and APGR. Four router approaches are evaluated:
  1. **Similarity-weighted ranking**: embedding-weighted Bradley–Terry comparison, solved at inference time.
  2. **Matrix factorization**: query/model latent scoring trained on preference data.
  3. **BERT classifier**: fine-tuned binary preference predictor.
  4. **Causal LLM classifier**: fine-tuned Llama 3 8B predicting preference labels.
- **ModelRouter Integration Status**:
  - Current config: `experiments/agent_pilot/configs/routellm.json` describes threshold routing between Fast and Strong pools.
  - `experiments/agent_pilot/policy.py` re-exports `RouteLLMPolicy` from `modelrouter.baselines.policy`, but the current source tree contains neither that class definition nor the previously cited `experiments/agent_pilot/baselines/routellm_adapter.py`.
  - The existing checkout and config do not establish that the local baseline reproduces the ICLR paper; no code change was made in this literature update.

```bibtex
@inproceedings{ong2025routellm,
  title={RouteLLM: Learning to Route LLMs with Preference Data},
  author={Ong, Isaac and Almahairi, Amjad and Wu, Vincent and Chiang, Wei-Lin and Wu, Tianhao and Gonzalez, Joseph E. and Kadous, M Waleed and Stoica, Ion},
  booktitle={The Thirteenth International Conference on Learning Representations},
  pages={34433--34448},
  year={2025},
  month={May},
  url={https://proceedings.iclr.cc/paper_files/paper/2025/hash/5503a7c69d48a2f86fc00b3dc09de686-Abstract-Conference.html}
}
```

---

## 2. Semantic Router / SR-KNN (vLLM Project & TwinRouterBench)

- **Paper Title**: TwinRouterBench: Evaluating Query and Agent Routing for Large Language Models
- **Authors**: CommonstackAI Research / vLLM Project Collaborators
- **Repository (Semantic Router)**: https://github.com/vllm-project/semantic-router.git
- **Upstream Git SHA (Semantic Router)**: `2ae3f3d2450721867ad77ff2119f8641d9fa924f`
- **Repository (TwinRouterBench)**: https://github.com/CommonstackAI/TwinRouterBench.git
- **Local Path**: `external/router_methods/semantic-router/`
- **Algorithm Description**:
  Semantic Router / SR-KNN implements State-Representation $k$-Nearest Neighbors ($k$-NN) and semantic embedding routing:
  1. Dense text embeddings via sentence encoders / semantic vectors.
  2. Multi-dimensional agent state projection (step index, phase, tool error feedback, token context pressure, remaining budget ratio).
  3. Calibrated distance weighting over nearest exemplar clusters predicting target capability tier (`Fast`, `Standard`, `Strong`, `Reasoning`).
- **ModelRouter Integration Status**:
  - Adapter implementation: `experiments/agent_pilot/baselines/sr_knn_adapter.py`
  - Policy class: `SRKNNPolicy` in `experiments/agent_pilot/policy.py`
  - Upstream Status: `SR_KNN_OFFICIAL_REPRESENTATION` (8-dimensional normalized state representation vector with distance-weighted k-NN voting over calibrated exemplar clusters).

```bibtex
@software{semantic_router_vllm,
  author = {vLLM Project and Aurelio AI},
  title = {Semantic Router: Superfast decision layer for LLMs},
  url = {https://github.com/vllm-project/semantic-router},
  year = {2024}
}

@article{twinrouterbench2024,
  title={TwinRouterBench: Evaluating Query and Agent Routing for Large Language Models},
  author={CommonstackAI},
  journal={GitHub Repository: CommonstackAI/TwinRouterBench},
  year={2024}
}
```

---

## 3. Scrouting / SuperScout

- **Paper**: *Scrouting: Cost-Aware Routing of Coding Agents by Scouting the Repository First*, arXiv:2608.04804v2, 2026-11-18. The PDF author block lists Mukunda NS, Adithyan Krishnan, Ishaan Bhola, and Dhruv Jaglan; arXiv metadata uses a different order, with the same four authors.
- **Official Paper**: [arXiv v2 page](https://arxiv.org/abs/2608.04804v2) · [official PDF](https://github.com/sxyq/Project-Code-Generation/blob/6d500f6b7a/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0370_Scrouting_arxiv-v2.pdf)
- **Upstream Repository**: [TransformerOptimus/superscout](https://github.com/TransformerOptimus/superscout)
- **Upstream Git SHA**: `af038e15f5ba7eabe9fcdd1ec683b368b1d4bd13` (`main`, observed 2026-12-03; the paper does not pin this commit).
- **Licenses**: repository code and paper source use Apache-2.0; `data/` uses CC-BY-4.0. These licenses do not alter the paper's authorship or publication record.
- **Released Materials**: router specification and weights, verify-then-strip gate, 266-task benchmark receipts and trajectories. The repository README says the Figure 4 decoding run and Figure 5 multilingual run are not included; the model, training corpus and router features are hosted separately on Hugging Face.
- **Paper Scope**: one route to a fixer after repository scouting, using task text and searcher hidden states. On SWE-bench Pro Python-266, the router and fixed cheapest Kimi-plus-handoff both solve 159 tasks; the no-router arm has slightly lower reported cost per solve ($0.227 vs. $0.230). This is a coding-agent task-level comparison, not recurring per-generation Model×Native Effort evidence.
- **Local ModelRouter Integration**: no SuperScout implementation was found under `our-project/code`; the upstream project is recorded as a method/reproduction source, not as an existing local adapter.

---

## 4. Handoff Curves

- **Paper**: *Handoff Curves: Initial Selection, Later Handoff, and Supervision Targets in Multi-turn LLM Routing*, Daniel Matos, Lu Liu, and Yanfeng Zhang, arXiv:2610.15993v1 (2026-10-11).
- **Official Paper**: [arXiv page](https://arxiv.org/abs/2610.15993v1) · [official PDF](https://github.com/sxyq/Project-Code-Generation/blob/97ce1a35bc49c1caceb7c5586681f3ae1d30fefc/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0371_Handoff_Curves_arxiv-v1.pdf)
- **Paper Code/Data**: arXiv does not list an author code repository; the paper says its 34,204-execution handoff dataset will be released. A separate [Hugging Face dynamic SWE-100 package](https://huggingface.co/datasets/danmts/jiuwen-router-twinrouterbench-heldout100) provides the Jiuwen Router run referenced by the paper, not the full handoff-curve source data. Its scoring instructions pin TwinRouterBench commit `31bcac576fcf2b80794db2d0ed1c27f26929ebd2`; this is the benchmark scorer version, not the paper's model implementation.
- **License**: the held-out-100 dataset page does not list a separate dataset license and says task content retains the original SWE-bench and source-repository licenses.
- **Paper Scope**: one permanent handoff at a selected turn/step. The primary 35B-start direct-router comparison establishes no later-handoff utility gain on BFCL or MultiWOZ; the 8B/BFCL secondary result is positive. Router computation is excluded from paper costs, and provider prompt-cache discounts are not physical cross-model KV reuse.
- **Local ModelRouter Integration**: no Handoff Curves adapter was found under `our-project/code`; keep the paper, benchmark scorer, Hugging Face run package, and any future local adapter as separate sources.

---

## 5. Agentic Routing / OpenSquilla

- **Paper**: *Agentic Routing: The Harness-Native Data Flywheel*, arXiv:2607.11399v1, submitted 2026-07-13; arXiv lists 15 authors.
- **Official Paper**: [arXiv v1 page](https://arxiv.org/abs/2607.11399v1) · [official PDF](https://github.com/sxyq/Project-Code-Generation/blob/55fa4fb5a897b722264209a4a8fc9372420f728f/论文与汇报/参考文献/PDF/S_核心/阶段三路由/L0372_Agentic_Routing_arxiv-v1.pdf)
- **Code**: the arXiv record links [OpenSquilla](https://github.com/TokenRhythm/opensquilla); current LICENSE is Apache-2.0. Current main is `96ad3e4017253f3791f343b508b886942e877e8d` (observed 2026-12-03); the paper does not pin an experiment commit.
- **Evidence**: DRACO singleton routing reports 52.33/$0.3729 versus same-harness Opus 4.8 at 52.36/$0.6559. The selected DRACO ensemble reports 60.82/$0.3766 versus Fable 5 at 59.80/$1.2122 and 94/100 coverage; proposer composition is fixed in Tables 3–6, while dynamic assembly appears in Table 7.
- **Scope and limits**: step-level harness-state routing and execution-labeled training records are direct system-design precedents. Results are aggregate DRACO/PinchBench points, not repository-generation tests; the report defers route-level analysis. It does not evaluate Native Effort, and the arena corpus and high-accuracy router remain unavailable.
- **Local ModelRouter Integration**: no OpenSquilla adapter was found under `our-project/code/src/modelrouter`; the prior local PDF has been migrated to shared library `L0372/v01`.

## 6. R2-Router

- **Paper**: *R2-Router: A New Paradigm for LLM Routing with Reasoning*, Jiaqi Xue, Qian Lou, Jiarong Xing, and Heng Huang; PMLR 306 / ICML 2026, pages 143255–143268.
- **Official Paper**: [PMLR page](https://proceedings.mlr.press/v306/xue26h.html) · [PMLR PDF](https://github.com/sxyq/Project-Code-Generation/blob/09054e7e8b97cc951d7f9114e30b1f364653d95f/论文与汇报/参考文献/PDF/A_高贡献/阶段三路由/L0319_R2-Router_PMLR-2026.pdf) · author manuscript [arXiv v2](https://arxiv.org/abs/2602.02823v2).
- **Evidence**: R2-Bench contains 30,968 queries across 20 categories, six query sources, 15 LLMs and 16 output budgets. Five random seeds report mean and standard deviation. Figure 5 reports similar quality with 4–5× lower total token cost than point-based baselines; Table 1 reports MMLU-Pro OOD AUDC 0.71 vs. 0.67 for CARROT-L.
- **Boundary**: budget is enforced through prompt-limited output length and truncation, not a provider-native reasoning-effort setting. Main tasks are not project-level Coding Agent runs. Main results use 16 discrete anchors; the introduction's six-anchor summary differs from the experimental configuration stated in §4.3.3.
- **Code and data**: the paper's code link redirects to [loopleap-lab/R2-Router](https://github.com/loopleap-lab/R2-Router); current README describes 11-model Ridge checkpoints, whereas the paper describes 15 models and MLPs, and does not pin an experiment commit. [R2-Bench](https://huggingface.co/datasets/JiaqiXue/R2-Bench) is published separately; its card lists MIT, while the code README also states MIT.
- **Unified identity**: ModelRouter #22 and proposal `R30`／[46] map to shared `L0319`; PMLR final is `v02`, arXiv v2 author manuscript is `v01`. Score 80/A.

---

## 7. MAAD Architecture Generation (Related; Not a Routing Baseline)

- **Paper**: *MAAD: Automate Software Architecture Design through Knowledge-Driven Multi-Agent Collaboration*, Ruiyin Li et al., arXiv:2507.21382v1, submitted 2025-07-28; arXiv DOI `10.48550/arXiv.2507.21382`.
- **Official Paper**: [arXiv v1](https://arxiv.org/abs/2507.21382v1) · [official PDF](https://arxiv.org/pdf/2507.21382v1) · [author replication repository](https://github.com/RuiyinL/MAAD).
- **Method and Evidence**: Analyst, Modeler, Designer, and Evaluator agents transform an SRS into 4+1 architecture views, design documentation, and ATAM/mismatch reports. Within the same MAAD workflow, the authors compare GPT-4o, DeepSeek-R1, and Llama 3.3 on the Space Fraction System; reported mismatch rates are 0.188, 0.313, and 0.188 respectively. RAG/no-RAG conditions both report 0.188 on that case.
- **Boundary**: The paper supports architecture-generation and foundation-model comparison, but does not implement query/task routing, compare per-agent model allocation, or report Coding Agent completion and cost outcomes. Keep it as adjacent architecture/model-evaluation evidence, not a routing-method baseline.
- **Shared Library**: Project-Code-Generation `L0216` (82/A), [full-text evidence note](https://github.com/sxyq/Project-Code-Generation/blob/453a5dc00/论文与汇报/参考文献/证据与笔记/L0216.md). The distinct later manuscript `L0081` is currently arXiv v2 (89/S, revised 2026-12-03); its v1 PDF remains because current proposal and Stage-1 work depend on it. [L0081 full-text evidence note](https://github.com/sxyq/Project-Code-Generation/blob/288e8ebe7/论文与汇报/参考文献/证据与笔记/L0081.md).

### ARC Requirement Compilation (Adjacent; Not a Routing Baseline)

- **Paper**: *Compiling Large Multi-Modal Requirement Documents into Runnable Software Systems: From an Agentic Test-Driven Perspective*, Weiyu Kong et al.; Proceedings of the ACM on Software Engineering, 3(ISSTA), Article ISSTA105, 2026. DOI `10.1145/3832196`; arXiv:2602.13723v6.
- **Official Paper**: [ACM DOI](https://doi.org/10.1145/3832196) · [arXiv v6](https://arxiv.org/abs/2602.13723v6) · [official PDF](https://arxiv.org/pdf/2602.13723v6).
- **Method and Evidence**: ARC compiles hierarchical multimodal requirement DSLs into architecture, interfaces, tests, and code with requirement-to-code traceability. Across six Web systems and 101 AppForge Android apps, three trials report 75.4%–91.9% Web test pass rates and 100% AppForge compilation but 31.2% test-suite pass; Web cases consume 11.8–27.02M tokens and 145.98–363.27 minutes.
- **Boundary**: This is a full requirement-to-system generator, not a query/task router; it does not compare routing policies or provider-native reasoning effort. The paper's experiments used an earlier Trae Agent implementation; the current compiler repository differs. Treat its results as adjacent evidence about end-to-end quality, traceability, and cost, not as a ModelRouter routing baseline.
- **Shared Library**: Project-Code-Generation `L0217` (93/S), [v6 PDF](https://github.com/sxyq/Project-Code-Generation/blob/83b879ed4/论文与汇报/参考文献/PDF/S_核心/阶段一架构生成/L0217_ARC_Requirement_Compilation_ISSTA2026_v6.pdf) and [full-text evidence note](https://github.com/sxyq/Project-Code-Generation/blob/83b879ed4/论文与汇报/参考文献/证据与笔记/L0217.md); current proposal Markdown bibliography item [20].
