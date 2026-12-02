# GitHub 与本地差异记录

## 1. 仓库状态（审计开始时）

| 项 | 值 |
|---|---|
| 路径 | `~/Desktop/Project/路由` |
| remote | `origin https://github.com/sxyq/modelrouter.git`（push 走 `git@github.com`） |
| 分支 | `main` |
| HEAD | `d939fe096` — `fix: recover capitalized proxy connection refusals` |
| 与远端 | `origin/main` 同为 `d939fe096`，无 ahead/behind |
| 已跟踪文件 | 18,277 |

## 2. 未提交改动（不属于本次审计）

```
 M our-project/results/benchmark/rq1/terminal-bench-2.0/20261112-v9-model-only/metrics/comparisons.json
 M .../metrics/cost_breakdown.csv
 M .../metrics/execution_span.json
 M .../metrics/per_episode.csv
 M .../metrics/per_strategy.csv
 M .../metrics/per_task.csv
 M .../review.md
?? .../metrics/._resource_observations.json
```

这 8 项来自 11-12 批次的既有工作，**本轮不 stage、不提交、不修改**。审计分支只添加 `our-project/docs/operations/checkpoint-audit-20261202/`。

## 3. 服务器侧

- A6000 `<PROJECT_ROOT>` **不是 Git 仓库**（无 `.git`），只有部署副本。
- 服务器与本地源码版本是否一致：`training_research.json.source_commit = 40932a7ce329faaa159fc483ce152a1f349684ad`，与本地 HEAD `d939fe096` **不同**。结论：历史训练使用的是旧提交，当前仓库已前进，**无法用本地 HEAD 复现历史训练**。这是 A/B/C 三档都存在的复现性缺口。

## 4. 本轮新增

```
our-project/docs/operations/checkpoint-audit-20261202/
├── 00_审查入口/  README.md, audit_scope.md, evidence_index.csv, coverage_report.json
├── 01_存储资产/  README.md, disk_summary.json, directory_inventory.csv, duplicate_groups.csv, file_inventory/
├── 02_模型检查点/ README.md, checkpoint_inventory.csv, checkpoint_inventory/*.csv, model_lineage.json,
│                  historical_missing_checkpoints.csv, loadability_evidence.json
├── 03_原始训练资料/ README.md, run_index.csv, laya/, kev/, other/, parameter_comparison.csv
├── 04_评估与科研依赖/ evaluation_index.csv, benchmark_checkpoint_mapping.csv, serving_dependencies.json,
│                      training_resume_dependencies.json, research_dependency_report.md
├── 05_清理策略审查/ README.md, existing_retention_policy_review.md, protected_checkpoints.csv,
│                    plan_A_conservative.csv, plan_B_research_core.csv, plan_C_minimal.csv,
│                    hold_for_review.csv, storage_projection.json
└── 06_核验与交接/  github_local_diff.md, missing_evidence.csv, validation_report.md,
                     publication_redaction_report.md, final_handover.md
```

## 5. 提交策略

- 分支：`audit/checkpoint-inventory-20261202`，从 `main@d939fe096` 切出。
- 只 `git add` 上述目录。
- 不使用 `--force`，不 rebase，不修改历史。
- 推送后核对 `git ls-remote` 的 SHA 与本地 HEAD 一致。
