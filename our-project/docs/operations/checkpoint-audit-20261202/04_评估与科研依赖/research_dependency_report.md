# 科研依赖报告（research_dependency_report）

## 1. 完整映射链

```
experiments/configs/*.json
   → 训练数据（data/laya, data/kev, data/公开数据）
      → 训练代码（our-project/code/src/modelrouter/**, 部署 HEAD 40932a7 见 training_research.json）
         → 训练参数（run.json.config / train_report.training）
            → Checkpoint（runs/**/checkpoints/**, models/*）
               → 评估（results/benchmark/rq1/**）
                  → 正式实验（RQ1 三批 + 联合 957 位置）
                     → 论文结论（results/README.md 已固定代表，不允许事后按终局分数重选）
```

## 2. 谁在用哪些权重（已实测）

| 使用方 | 实体 | 证据 |
|---|---|---|
| Router Serving :8000 | `F05-e01`（经 `F05/checkpoints/best -> epoch_01`） | `runs/router_serving/server.log`：`Loading Laya RLAgent from .../F05/checkpoints/best`，`ckpt=epoch_01` |
| Router Serving :8000 | `models/kev-4b-adapter` | 同上：`Loading Kev checkpoint from <PROJECT_ROOT>/models/kev-4b-adapter` |
| Router Serving :8000 | `models/qwen3.5-4b-base` | `lsof -p 327621` 显示两个 `model.safetensors` 分片处于打开状态 |
| 正式 RQ1 11-08 批 | `LAYA-BASE-421M`、`V9-K3-GLM-LAYA-20261108`、`KEV-BASE-ADAPTER`、`V9-K3-GLM-KEV-20261108` | `20261108-v9-rq1-glm/model_entities.json` |
| 正式 RQ1 11-11 批 | `LAYA-BASE-421M`、`V9-K3-GLM-LAYA-20261111`、`KEV-BASE-ADAPTER`、`V9-K3-GLM-KEV-20261111` | `20261111-v9-joint-followup/model_entities.json`（18 updates） |
| 断点续训 | `F15-e01` | `training_research.md` L51：F15 可恢复 `epoch_01/61180` |
| 课程父权重 | `R1-e01`、`R2-e01` | `checkpoint_inventory_and_pruner.py` 默认 `pinned_checkpoint_ids` |

Serving 进程 `/health` 于 2026-12-02 23:45 返回 `models_loaded {laya:true, kev:true}`、`weights_loaded {laya:true, kev:true}`、显存 1,207 MB / 49,140 MB，运行 33 天。

## 3. 论文版本锁定关系

- 11-08 批（seed42）与 11-11 批（seed43）各自使用**事前声明**的代表：11-08 用 17 updates 的 GLM 实体，11-11 用 18 updates 的 GLM 实体。
- `results/README.md` 明确：`旧89题seed42训练代表仍为11-08实体`，`11-11各18更新代表`。
- **禁止**用 11-12 的终局分数回选训练版本；11-12 只是评估续跑，不产生新权重。

## 4. 可重下载 vs 不可替代

| 类别 | 对象 | 判断 |
|---|---|---|
| 可重下载 | `models/qwen3.5-4b-base`、`models/laya-421m` 的原始权重 | 有公开来源，但**版本对齐成本高**，本轮仍列为保护 |
| 可重建 | `V9_LAYA_STEP_002`（STEP_001 缺失后的重跑） | 有代码有数据即可重跑，但不是原物 |
| 不可替代 | 所有含 `optim_state.pt` 的恢复点、所有正式 RQ 代表、`STEP_001-e01`（已丢失） | 删除即永久失去 |
| 仅元数据可留 | F12/F13/F14 等被标 `METADATA_ONLY` 的中间 epoch | run.json 已保存指标，实体可转元数据 |

## 5. 独特科研价值（分数低也不能删）

| 实体 | 理由 |
|---|---|
| `P0_B01_C01_QB_PB-e02`、`P0_B03_C01_QB_PB-e02` | 旧核心池 5 份中仅存 2 份，是旧协议唯一实体证据 |
| `V9_LAYA_STEP_002-e01` | 唯一能说明“STEP_001 缺失后如何续接”的实验 |
| `R1-e01`、`R2-e01` | 课程学习父权重，删除后课程链无法复现 |
| `V9-K3-*-20261107` | HY4 历史池唯一实体，与 GLM 池对照用 |

## 6. 冲突与风险

1. **Serving 无显式保护**：`is_mandatory_checkpoint()` 只保护“运行中的 run / pinned / old core / new core / global best”，不识别 `serving_references`；`F05-e01` 的标签是 `PRUNED_LOW_SCORE`，按现行规则可被删。
2. **4 个 `MISSING`**：`P0_B04_C07`、`P0_B02_C03`、`P0_B01_C04`、`P0_B04_C02` 的 `run.json` 记 `RETAINED_TOP_K` 且 `weights_saved=true`，实体已不存在——保留记录与磁盘不一致，说明历史裁剪未回写状态。
3. **旧协议之外的实体全部可裁**：pruner 的 Top-5 只认 `MR-FULL-GRADED-P0-DATA-REPAIR-v1`，V9/GLM 实体在该脚本视角下全部 `PRUNABLE`。

## 7. 结论

- **必须保留**：`F05-e01`、`models/kev-4b-adapter`、`models/qwen3.5-4b-base`、`V9-K3-GLM-{LAYA,KEV}-2026110{8,11}`、`models/laya-421m`、`F15-e01`、`R1/R2-e01`。
- **建议保留**：两个 P0 旧核心、`STEP_002/004/009/010`、HY4 两个实体、Kev C03/C04/R11/C09。
- **可转元数据**：F12/F13/F14 六个 epoch、`V9_LAYA_001-e02`、`STEP_007/008`、Kev smoke/test。
- **可直接释放**：`V9-K3-GLM-LAYA-20261111/checkpoint_latest`（重复副本）。
