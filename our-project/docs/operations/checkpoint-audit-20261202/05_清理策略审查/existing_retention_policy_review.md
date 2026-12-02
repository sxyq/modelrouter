# 现存自动保留与裁剪机制审查

> 结论先行：**当前机制对“正式科研资产”没有可靠保护，且在磁盘低于 20% 时会自动真实删除。**本轮只报告，不修改、不部署。

## 1. 机制地图

| 模块 | 职责 | 是否含删除 |
|---|---|---|
| `checkpoint_retention.py` | 公共门面，聚合 metrics/identity/policy/disk/writer | 否（转发） |
| `checkpoint_policy.py` | 双池保留决策：旧核心池、新核心池 15%、Top 30%、冷启动 Top-2 | 否（决策） |
| `checkpoint_disk.py` | 磁盘状态、强制保护判定、**两阶段清理**、预检 | **是**（`shutil.rmtree`，L387） |
| `checkpoint_inventory.py` | 扫描 `run.json` 并评估全部节点 | 否 |
| `checkpoint_writer.py` | epoch 落盘、best/latest 软链、完成时删临时恢复点 | **是**（L153/166/201） |
| `checkpoint_identity.py` | checkpoint 身份、排序、可比性 | 否 |
| `checkpoint_inventory_and_pruner.py` | 独立脚本：TOP5_CORE + 白名单裁剪 | **是**（`shutil.rmtree`，L346） |
| `v9/runtime/checkpoint.py` | V9 原生加载 | 否 |

## 2. 实际生效的阈值

来源：`checkpoint_metrics.py` L32–L71。

| 常量 | 值 | 含义 |
|---|---|---|
| `DEFAULT_ACTIVE_BUDGET_BYTES` | 120 GiB | 活跃权重预算 |
| `DISK_WARN_FREE_PCT` / `DISK_STOP_FREE_PCT` | 25% / **20%** | 告警 / 停止新 Run |
| `DISK_WARN_FREE_BYTES` / `DISK_STOP_FREE_BYTES` | 300 GiB / **200 GiB** | 同上（绝对值） |
| `RETENTION_TARGET` | 0.30 | 每组保留 Top 30% |
| `COLD_START_TOP_K` | 2 | 组内不足 5 个 Run 时的临时上限 |
| `MAX_CORE_CHECKPOINTS` | 5 | 旧核心池硬上限 |
| `NEW_CORE_POOL_RATIO` | 0.15 | 新核心池约 15% |
| `OLD_CORE_CHECKPOINT_IDS` | 5 个 `P0_*` | 永久保留 |
| `NEW_PROTOCOL_VERSION` | `MR-FULL-GRADED-P0-DATA-REPAIR-v1` | 仅该协议参与 Top-5 评选 |

**当前实测：可用 447.6 GiB，占比 12.7%，已低于 20% 停止阈值。**

## 3. 六个高危问题

### R1（严重）预检会真实删除

`checkpoint_disk.py` L462–L470：

```python
needs_cleanup = (projected_active > budget or before["stop_triggered"]
                 or projected_free < stop_free_bytes or projected_free_pct < stop_free_pct)
if needs_cleanup:
    cleanup_result = manager.two_phase_cleanup(..., dry_run=False)
```

`pre_run_disk_check()` 是训练入口的常规预检，不是人工清理命令。当前磁盘已满足第三条与第四条，**下一次启动任何 Run 都会触发真实删除**，而不是“只告警”。

### R2（严重）Serving 权重不在保护范围

`is_mandatory_checkpoint()`（L39–L77）只保护五类：运行中的 run、`PINNED_PARENT`、`OLD_CORE_POOL`、无决策记录的节点、`NEW_CORE_POOL`、`is_global_best`。
没有 `serving` 维度。`F05-e01` 的 `retention_status=PRUNED_LOW_SCORE`、run 已 completed，因此**不在任何保护类**，但它正是 Port 8000 在线加载的权重。

### R3（严重）独立 pruner 的默认参数是旧实验阶段

`checkpoint_inventory_and_pruner.py`：

- `--active-runs` 默认 `F02`（早已结束）；
- `--pinned-ckpts` 默认 `R1-e01,R2-e01`；
- Top-5 只从 `protocol_version == "MR-FULL-GRADED-P0-DATA-REPAIR-v1"` 中选；
- 其余协议（全部 V9/GLM 实体、所有 Kev Adapter）直接进入 `PRUNABLE`；
- 保护路径只匹配 `/models/`、`/data/`、`/external/`、`/.venv/`、`/.git/`，`runs/**` 不受保护。

按默认参数运行，43 个实体里只有 5 个能留下。

### R4（中）dry-run 也有写副作用

`main()` 在 `--execute` 关闭时仍会写 `--out-manifest`（默认 `runs/top5_core_checkpoint_manifest.json`），覆盖历史清单。**不能假设 dry-run 无写入。**

### R5（中）删除粒度是整个 epoch 目录

`shutil.rmtree(tpath)` 会一并删除 `epoch_metrics.json`、`recovery_state.json` 等目录内文件。`run.json.history` 仍保留指标，但**checkpoint 局部证据消失**，与“100% 保留所有被删节点的评估指标”设计目标不完全一致。

### R6（低）体积统计只算直属文件

`scan_all_checkpoints()` 里 `for f in ckpt_dir.glob("*"): if f.is_file()`，不递归；带 `tokenizer/`、`encoder/` 子目录的实体被低估，导致“预计释放”偏小。

## 4. 规则有效性核对

| 规则 | 是否仍适用 | 说明 |
|---|---|---|
| 旧核心池 5 份 | 部分 | 现存仅 2 份（`P0_B01_C01`、`P0_B03_C01`），另外 3 份已不在盘 |
| 新核心池 15% | 未见生效痕迹 | 当前 43 个实体中没有 `NEW_CORE_POOL` 标签 |
| Top 30% + 冷启动 2 | 与现状脱节 | 当前最大 group 也只有 5 个可比 Run，冷启动规则会主导 |
| `PINNED_PARENT` | 仍适用 | R1/R2 实体在盘，但 `loadable` 字段缺失 |
| `EXPLICIT_PIN` | 仍适用 | `STEP_006` 带该标签 |
| `RETAINED_BEST` | 不可信 | `F05-e01` 是 `PRUNED_LOW_SCORE`，仍有实体且在服务 |
| 磁盘 20% 停止线 | **已触发** | 12.7% free，预检将直接清理 |

## 5. 数据一致性问题

`historical_missing_checkpoints.csv` 中 4 个 `MISSING`：

```
P0_B04_C07_QB_PB-e02   RETAINED_TOP_K  weights_saved=true  实体不存在
P0_B02_C03_QB_PB-e02   RETAINED_TOP_K  weights_saved=true  实体不存在
P0_B01_C04_QB_PB-e02   RETAINED_TOP_K  weights_saved=true  实体不存在
P0_B04_C02_QB_PB-e02   RETAINED_TOP_K  weights_saved=true  实体不存在
```

保留记录没有随物理删除回写，说明“元数据即事实”的假设不成立。

## 6. 建议（本轮不实施）

1. 在 `is_mandatory_checkpoint()` 增加 `serving_references` 与 `benchmark_references` 判据。
2. 把 `pre_run_disk_check()` 的低磁盘分支改为 `dry_run=True` + 显式告警，真实删除必须由人确认。
3. pruner 的 `--active-runs` / `--pinned-ckpts` 默认值改为从 manifest 读取，禁止硬编码。
4. Top-5 评选按 `protocol_version` 分组，禁止跨协议统一排名，也禁止把非新协议一律视为可删。
5. `--out-manifest` 在 dry-run 时写独立文件名，避免覆盖历史清单。
6. 删除前把 `epoch_metrics.json`、`recovery_state.json` 复制到 `run.json` 同级归档目录。
7. 修复 `scan_all_checkpoints()` 的递归统计。

## 7. 结论

现行机制的设计目标是“在 120 GiB 预算内保住 5 个最优模型”，它服务的是**旧协议的自动训练流水线**，不是“保住论文资产”。在 43 个实体、跨 5 个家族、含在线 Serving 的当前状态下，**任何自动裁剪都不能直接运行**。
