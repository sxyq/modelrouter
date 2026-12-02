# 19 清理方向纠正与最终 Checkpoint 精简（第 3 版）

> 本目录是 **唯一执行依据**。任何与本目录冲突的旧清单（尤其是 `delete_files.csv` 的 254 行版本）一律作废。
> **执行状态（2026-12-03 02:05）：已执行。** `delete_weights_only.csv` 41/41 通过
> inode/大小/mtime/sha256/占用核验后逐条 `unlink`，实际释放 20.755 GiB，0 条跳过。
> 31 个实体目录中的全部 JSON / 日志 / Tokenizer / 配置原样保留，台账状态已改为 `METADATA_ONLY`。
> 执行明细见 `execution_record_20261203.csv`。


> 本轮为调查与审批材料，**未执行任何删除**。

- 生成时间：2026-12-03
- 基准提交：`f8ea79eae674066328e7f0f4af193952a6a669aa`
- 审查对象：43 个实体 Checkpoint / 448 个文件，权重合计 38.57 GiB
- 服务器：A6000，只读扫描

---

## 1. 本轮修正了什么

| 审查意见 | 处理 | 证据位置 |
|---|---|---|
| KEV-V8-R11 应从 DROP 改为 KEEP | 已改为 `KEEP`，保留 12 个实体，精简 31 个 | `keep_list.csv`、`checkpoint_decisions.csv` |
| 只允许删除权重与优化器文件 | 新增 `delete_weights_only.csv`，41 个文件；旧 254 行清单标记 `FORBIDDEN_DO_NOT_EXECUTE` | `delete_weights_only.csv`、`delete_files.csv` |
| 科研归档不完整，Kev 字段大量为空 | 重建 43 份归档，直接嵌入 Kev 的 `training_config.json` / `training_metrics.json` / `val_metrics.json` / `report.json` / `rows.json` / `predictions.jsonl` / README | `research_archive/`、`research_archive_index.csv` |
| NaN 与非标准 JSON | 保留原文件，解析时 `NaN/Infinity → null` 并记录 `_nan_fields` 路径 | `research_archive/F14-TEMP-RECOVERY.json` |
| V9 17/18 updates 要进参数台账 | 新增 `normalized_training_parameters.csv`，`updates_inherited=TRUE` + 真实 `optimizer_steps` | 同左 |
| 删除前安全核验 | 12/12 保留实体通过结构+全量张量读取；41 个文件逐个记录 inode/mtime/nlink/sha256 | `loadability_verification.csv`、`delete_weights_only.csv` |
| ai-serving 永久排除 | 269.3 GiB 全量冻结，含未来新增 | `ai_serving_protection.csv` |

---

## 2. 最终保留清单：12 个实体 / 17.965 GiB

| # | checkpoint_id | GiB | 类别 | 保留理由 |
|---:|---|---:|---|---|
| 1 | `LAYA-BASE-421M` | 0.785 | 基座 | 全部 laya 实验起点；Serving 依赖 |
| 2 | `KEV-BASE-ADAPTER` | 0.126 | 基座 | Serving 直接加载；RQ1 两批 parent |
| 3 | `QWEN35-4B-BASE` | 8.680 | 基座 | Kev 共享基座，Serving mmap |
| 4 | `F05-e01` | 0.785 | 在服 | Port 8000 实际加载（`best -> epoch_01`） |
| 5 | `F11-e01` | 0.785 | 历史最佳 | 固定验证集最佳（`RETAINED_BEST`） |
| 6 | `F15-e01` | 3.922 | 续训断点 | 唯一含 `optim_state.pt` |
| 7 | `V9_LAYA_STEP_010-e03` | 0.785 | V9 代表 | 步骤链最新（STEP_001 已丢失） |
| 8 | **`KEV-V8-R11`** | 0.126 | 历史代表 | **本轮新增**：固定验证集 + 接续科研代表 |
| 9 | `V9-K3-GLM-LAYA-20261108` | 0.785 | 正式 RQ1 | seed42 Laya |
| 10 | `V9-K3-GLM-KEV-20261108` | 0.126 | 正式 RQ1 | seed42 Kev |
| 11 | `V9-K3-GLM-LAYA-20261111` | 0.785 | 正式 RQ1 | seed43 Laya |
| 12 | `V9-K3-GLM-KEV-20261111` | 0.126 | 正式 RQ1 | seed43 Kev |

`17.965 GiB` 已扣除第 11 项内部 `checkpoint_latest/` 的重复副本（0.785 GiB，本轮删除）。

---

## 3. 删除清单：31 个实体 / 41 个二进制 / 20.755 GiB

| 分组 | 实体数 | 文件 | GiB | 说明 |
|---|---:|---:|---:|---|
| 历史 V8 候选 | 10 | 18 | 1.16 | R01、R12、EXT-01、EXT-01-CHECKPOINT、HOMO×2、HOMOLOGOUS×2、V9-001、V9-K3-KEV-20261107 |
| Laya F12–F14 | 7 | 8 | 6.28 | 中间 epoch ×6 + 失败恢复点（含 3.14 GiB 优化器状态） |
| V9 中间步骤 | 8 | 8 | 6.28 | STEP_002/003/004/006/007/008/009 + V9_LAYA_001 |
| 旧 P0 核心池 | 2 | 2 | 1.57 | B01_C01、B03_C01 |
| 课程训练 R1/R2 | 2 | 2 | 1.57 | 正式 RQ 不依赖，删除后需重训 |
| V9 11-07 旧批 | 1 | 1 | 0.785 | 被 11-08/11-11 取代 |
| 重复导出 | 1 | 1 | 0.785 | `checkpoint_latest` 与父目录 sha256 相同 |
| **合计** | **31** | **41** | **20.755** | |

按文件名：`model.safetensors` 21、`adapter_model.safetensors` 9、`head.pt` 10、`optim_state.pt` 1。

**逐文件明细**（inode、mtime、nlink、sha256、是否被进程打开）见 `delete_weights_only.csv`。41 个文件 inode 互不相同，`nlink` 全为 1，无符号链接，`open_by_process` 全为 `false`。

---

## 4. 只删二进制的边界

允许进入白名单的文件名，仅四类：

```
model.safetensors
adapter_model.safetensors
head.pt
optim_state.pt        （仅 F14-TEMP-RECOVERY 的失败恢复点，1 个）
```

明确 **不删除**：`config.json`、`adapter_config.json`、`rl_agent_config.json`、`training_config.json`、`training_metrics.json`、`val_metrics.json`、`val_metrics/`、`report.json`、`rows.json`、`predictions.jsonl`、`train.log`、`cursor.json`、`recovery_state.json`、`README.md`、`chat_template.jinja`、`tokenizer*`、`encoder/config.json`。

这 31 个目录因此保留 **0.381 GiB 文本与 Tokenizer**（旧方案会连同这些一起删掉）。

`delete_files.csv` 现只含一行 `FORBIDDEN_DO_NOT_EXECUTE`；旧 254 行完整保留在 `delete_files_superseded_254_rows.csv`，并加 `executable=NO` 列。

---

## 5. 科研归档

`research_archive/` 下 43 份 JSON（含 31 个被删实体），共 2.32 MB，嵌入 250 份原始文档。每份包含：

- 实体身份、决策、台账字段、权重 SHA256；
- 目录内**全部文件的路径 / 字节 / 修改时间 / SHA256**；
- 原始文本内容（JSON 解析后规范化、Markdown/日志原文）；
- 该 epoch 的 `run.json` history 记录（含 S1/S2/S3 指标、global_step、retention 原因）；
- Kev 的 `training_config.json`（56 项参数）、`training_metrics.json`（21 项）、`val_metrics`（18 项）、`report.json`、`rows.json`、`predictions.jsonl`。

**Kev 归档覆盖度**（此前为空的部分）：

| 节点 | config args | training_metrics | val_metrics | predictions |
|---|---:|---:|---:|---|
| KEV-V8-R11 | 56 | 21 | 18 | 有 |
| KEV-V8-R01 / R12 | 56 | 21 | 18 | 有 |
| KEV-V8-EXT-01 | 56 | 21 | 18 | 有 |
| KEV-V8-HOMO-e01/e02 | 56 | 21 | 18 | 有 |
| KEV-V9-001 | 56 | 26 | 18 | 有 |
| V9-K3-GLM-KEV-20261108/11 | 56 | 21 | — | 评估在 Benchmark 批次内完成 |
| KEV-BASE-ADAPTER | 43 | 12 | — | 原始 adapter 训练记录 |

**NaN 处理**：`F14-TEMP-RECOVERY/recovery_state.json` 含 107 处 `NaN`。归档保留原文件与 SHA256，解析值转 `null`，并在 `_nan_fields` 列出 80 条路径（如 `history[0].validation.S1.loss`），不臆造数值。

**V9 参数纠错**（写入 `normalized_training_parameters.csv`，不是只改说明）：

| 实体 | `updates` 字段 | 实际增量 | 来源 |
|---|---:|---:|---|
| V9-K3-GLM-LAYA/KEV-20261108 | 7313（继承常量） | **17** | `iterations/20261108-v9-k3-training/*_training.json` |
| V9-K3-GLM-LAYA/KEV-20261111 | 7313（继承常量） | **18** | `iterations/20261111-v9-rq4-joint/*_training.json` |
| V9-K3-LAYA/KEV-20261107 | 7313 | UNKNOWN | 无对应迭代记录 |

---

## 6. 清理前安全核验

**可加载性（12/12 通过）** — `loadability_verification.csv`

- 8 个 Laya 全量实体：`encoder/config.json` 可解析 + `model.safetensors` 全部张量逐个读取（206 tensors / 842,609,220 B）+ tokenizer 完整；
- F15：额外 `optim_state.pt` 用 `torch.load(mmap=True)` 读出 5 组状态；
- 4 个 Kev Adapter：`adapter_model.safetensors` 496 tensors + `head.pt` `torch.load` 成功（14–15 项）；
- `QWEN35-4B-BASE`：2 分片与 index 一致（738 tensors / 9,319,828,056 B）；12 个 LoRA target module 在基座权重中全部可解析；
- `KEV-BASE-ADAPTER` 的 `adapter_config` 声明 HF id `Qwen/Qwen3.5-4B-Base`，本地同架构基座存在 → `LOADABLE_VERIFIED_WITH_LOCAL_BASE`。

未做完整前向推理（避免占用 GPU 与服务资源），验证到"权重可完整读取 + 结构自洽 + 基座可解析"这一层。

**`checkpoint_latest` 是否被运行引用**：在 `experiments/`、`our-project/code/src` 中全文检索 `checkpoint_latest`，**0 命中**；Serving 加载路径为 `F05/checkpoints/best -> epoch_01`，不经过该目录。删除其 `model.safetensors` 不影响默认加载。

**head-only 实体**：`KEV-V8-EXT-01-CHECKPOINT` 只有 `head.pt`（`adapter_model.safetensors` 缺失，台账 `CORRUPT`）。其 `head.pt` 与 4 个保留 Adapter 的 `head.pt` **哈希均不同**，不构成依赖 → 可删。

**符号链接**：17 条 `best`/`latest` 链接中 9 条指向被删 epoch，删除后会悬空（见 `symlink_impact.csv`）。F05/F11/F15 的 `best` 指向保留实体，不受影响。悬空链接不在删除白名单内，**保持原样**，仅记录影响。

---

## 7. 绝对保护

`ai-serving/models` 下 6 个模型族、269.3 GiB 全部 `ABSOLUTE_PROTECTED`，包含未来新增模型，不删、不迁移、不转换、不压缩。清单见 `ai_serving_protection.csv`。

---

## 8. 释放预算

**本轮批准范围 = 20.755 GiB**（`22,285,373,440` 字节实际占用）。

上下文口径（非本轮执行范围）：

| 档位 | GiB | 组成 |
|---|---:|---|
| S1 | 33.05 | checkpoint 20.755 + 回收站 1.2 + 缓存 7.0 + serving tmp 4.1 |
| S2 | 73.33 | + verifier 31.4 + 闲置环境 8.88 |
| S3 | 142.94 | + 归档后 benchmark 46.3 + 公开数据 23.3 |
| S4 | 254.24 | + Docker VM 111.3（需停机 shrink） |

---

## 9. 文件清单

| 文件 | 用途 |
|---|---|
| `keep_list.csv` | 12 个保留实体 |
| `drop_list.csv` | 31 个删除实体 |
| `checkpoint_decisions.csv` | 43 行逐项决策（含理由、依赖、归档路径） |
| **`delete_weights_only.csv`** | **41 个待删二进制（唯一执行清单）** |
| `delete_files.csv` | 禁止执行标记 |
| `delete_files_superseded_254_rows.csv` | 旧清单留档，`executable=NO` |
| `research_archive/` | 43 份科研归档 |
| `research_archive_index.csv` | 归档索引 + SHA256 |
| `normalized_training_parameters.csv` | 规范化参数台账（含 V9 17/18） |
| `loadability_verification.csv` | 12 个实体可加载性证据 |
| `symlink_impact.csv` | 17 条符号链接影响 |
| `pre_delete_checklist.md` | 执行前复核步骤 |
| `summary.json` / `budget_recalculated.json` | 机器可读汇总 |
| `ai_serving_protection.csv` | 永久保护清单 |

---

## 10. 执行前置条件（尚未执行）

1. 独立审查确认 `delete_weights_only.csv` 41 行；
2. 执行前逐文件复核 `inode + mtime + sha256` 未变化；
3. 确认无进程打开（当前 `lsof` 为 0）；
4. `kev-4b-adapter` 若仍需以 `Qwen/Qwen3.5-4B-Base` 加载，先固化本地基座指向，避免离线时拉取 HF；
5. 自动裁剪补丁尚未部署，**在补丁生效前不要启动训练**（`pre_run_disk_check` 会在可用空间 < 20% 时触发真实清理）。

执行方式必须是按 `delete_weights_only.csv` 的精确路径逐条 `unlink`，禁止目录递归。
