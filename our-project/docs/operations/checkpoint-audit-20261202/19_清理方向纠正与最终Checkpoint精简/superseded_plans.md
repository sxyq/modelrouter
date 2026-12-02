# 旧方案作废对照

## 1. 逐条作废

| 旧文件 | 旧条目 | 旧数值 | 新状态 | 新文件 |
|---|---|---:|---|---|
| `17_.../plan_S2_aggressive.csv` | U06 Krea-2 | 33.4 | 作废（模型冻结） | `19_.../ai_serving_protection.csv` |
| `17_.../plan_S2_aggressive.csv` | U07 TripoSG | 7.4 | 作废（模型冻结） | 同上 |
| `17_.../plan_S3_deep_cleanup.csv` | U12 MiniMax bf16 文本编码器 | 48.0 | 作废 | 同上 |
| `17_.../plan_S3_deep_cleanup.csv` | U13 MiniMax fl2va int8 | 31.7 | 作废 | 同上 |
| `17_.../plan_S3_deep_cleanup.csv` | U15 MiniMax fl2va pruned | 19.5 | 作废 | 同上 |
| `17_.../plan_S3_deep_cleanup.csv` | U16 MiniMax nvfp4 | 14.6 | 作废 | 同上 |
| `17_.../plan_S3_deep_cleanup.csv` | U17 MiniMax w4a8 | 6.8 | 作废 | 同上 |
| `17_.../plan_S3_deep_cleanup.csv` | U14 image 变体（HOLD） | 19.5 | 解除 HOLD，转强制保护 | 同上 |
| `17_.../plan_S4_minimal.csv` | U21 Drama3 | 22.4 | 作废（模型冻结） | 同上 |
| `17_.../plan_S4_minimal.csv` | U22 PCG 实验结果 | 14.6 | 降级为 HOLD（未决） | `19_.../README.md` §5 |
| `17_.../plan_S4_minimal.csv` | U23 bridge/jinghe | 7.0 | 降级为 HOLD（未决） | 同上 |
| `05_.../plan_B_research_core.csv` | 保留 25 个 checkpoint | 25 | 作废 | `19_.../checkpoint_decisions.csv`（11 个） |
| `05_.../plan_C_minimal.csv` | 保留 6 个 | 6 | 作废 | 同上 |

## 2. 预算变化

| 方案 | 旧（GiB） | 新（GiB） | 差 |
|---|---:|---:|---:|
| S1 | 13.36 | 33.60 | +20.24（checkpoint 精简并入） |
| S2 | 94.47 | 73.88 | −20.59 |
| S3 | 296.63 | 143.48 | −153.15 |
| S4 | 471.39 | 254.78 | −216.61 |

净效果：**上限从 471 降到 255 GiB**，减少的 216 GiB 全部是 ai-serving 模型退出清理范围所致。

## 3. 仍然有效的旧文件

| 文件 | 有效性 |
|---|---|
| `02_模型检查点/checkpoint_inventory.csv` | 有效（数据源） |
| `04_评估与科研依赖/*` | 有效（依赖依据） |
| `05_.../existing_retention_policy_review.md` | 有效（风险分析未变） |
| `05_.../protected_checkpoints.csv` | **部分作废**：由 19 的 keep_list 取代 |
| `11`–`16` 的扫描数据 | 有效（只读统计，不受方向影响） |
| `17_.../execution_prerequisites.md` | 有效（安全前置条件不变） |

## 4. 执行时的唯一依据

正式清理必须且只能使用：

```
19_.../keep_list.csv        ← 保留白名单（11 条）
19_.../delete_files.csv     ← 精确删除路径（254 条）
19_.../ai_serving_protection.csv ← 禁止触碰清单
```

任何与此冲突的旧 CSV 都不得作为执行输入。
