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
