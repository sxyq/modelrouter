# ModelRouter 全历史训练资产盘点与 Checkpoint 清理预审（2026-12-02）

> 本目录是**清理前**的专项调查与证据归档，不含任何删除动作。
> 审计对象：`sxyq/modelrouter` 在 A6000（`<A6000_HOSTNAME>` / `<A6000_HOST>`）与本地 Mac 的实际训练资产。
> 审计时间：2026-12-02 23:33 – 2026-12-03 00:05（Asia/Shanghai）。

## 1. 一句话结论

ModelRouter 现存**实体训练权重只有 38.57 GiB / 43 个实体**，不是 400 GB；所谓 400 GB 的大头是 **197 GiB 的 Docker VM 镜像盘**（内含 101 个 benchmark 镜像、134.7 GB，其中 119.5 GB 可回收）和 45.6 GiB 的 benchmark 产物，这两类都不属于 checkpoint。

## 2. 核心数字

| 指标 | 实测值 | 证据 |
|---|---:|---|
| 扫描文件总数 | 431,144 | `coverage_report.json` |
| 权重文件数 | 59 | `../02_模型检查点/checkpoint_inventory.csv` |
| 实体 checkpoint / 模型目录 | 43 | 同上 |
| 实体权重总量 | 41,412,346,248 B = **38.57 GiB** | 逐文件 sha256 + stat |
| 索引 Run 数 | 129 | `../03_原始训练资料/run_index.csv` |
| 逐 epoch 历史记录 | 254 | `run_history.csv`（未随仓库发布，见 `missing_evidence.csv` M001） |
| 历史上缺失/已清理节点 | 234 | `../02_模型检查点/historical_missing_checkpoints.csv` |
| 精确重复权重组 | 1 组，842,609,220 B | `../01_存储资产/duplicate_groups.csv` |
| 根分区 | 3.44 TiB 总 / 2.82 TiB 用 / **447.6 GiB 可用** / 87% | `df -B1` 2026-12-02 23:39 |
| 当前 Serving | 进程 327621，laya+kev 均已加载，显存 1.2 GB | `/health` + `server.log` |

## 3. 六个必须知道的事实

1. **`F05-e01` 的状态字段与实体矛盾**：`run.json` 记 `PRUNED_LOW_SCORE`，但 `freed_bytes=0`，实体 803.6 MB 仍在盘且 `loadable=true`；Port 8000 的 Serving 正是经 `checkpoints/best -> epoch_01` 加载它。**任何按 `retention_status` 做的清理都会误删在线权重。**
2. **`V9-K3-GLM-LAYA-20261111/checkpoint_latest` 是纯副本**：与同目录 `model.safetensors` sha256 完全一致，842.6 MB，可无风险释放。
3. **`V9_LAYA_STEP_001-e01` 已被删且不可替代**：2026-11-02 11:05:32 台北，`outside_new_core_pool_15pct_quota(1/2)`，846,196,996 B。`STEP_002` 是后来按原 Trainer 重跑的**另一条实验**，不得冒充 STEP_001。
4. **`KEV-V8-EXT-01/checkpoint` 不完整**：目录里只有 `head.pt`（5,384,063 B），没有 `adapter_model.safetensors`，不能当完整 checkpoint 用。
5. **自动清理机制会在磁盘紧张时真实删除**：`pre_run_disk_check()` 在 `free% < 20%` 时直接调用 `two_phase_cleanup(dry_run=False)`，不是只报警。当前 `free=12.7%` 已低于该阈值，**下一次启动训练就会触发真实裁剪**。
6. **保留规则只认旧协议**：`checkpoint_inventory_and_pruner.py` 的 Top-5 只从 `protocol_version == "MR-FULL-GRADED-P0-DATA-REPAIR-v1"` 里选，其余协议（含全部 V9/GLM 实体）一律 `PRUNABLE`；其默认 `--active-runs F02`、`--pinned-ckpts R1-e01,R2-e01` 也是旧实验阶段的硬编码。

## 4. 目录导航

| 目录 | 内容 |
|---|---|
| `00_审查入口/` | 本文件、审计范围、证据索引、覆盖率 |
| `01_存储资产/` | 磁盘汇总、目录级清单、重复组、400 GB 口径解释 |
| `02_模型检查点/` | 43 行逐检查点台账（41 字段）、按家族分片、血缘、历史缺失、可加载性证据 |
| `03_原始训练资料/` | 129 个 Run 的参数索引、Laya/Kev 分片、9 组参数签名对比、Kev 26 项候选账本 |
| `04_评估与科研依赖/` | 评估批次、benchmark→checkpoint 映射、Serving/续训依赖、依赖报告 |
| `05_清理策略审查/` | 现行保留机制审查、保护清单、A/B/C 三档预案、HOLD 清单、空间预测 |
| `06_核验与交接/` | Git 差异、缺失证据、验证报告、脱敏报告、交接说明 |

## 5. 三档预案速览

| 方案 | 保留实体 | 拟释放 | 剩余实体权重 | 适用判断 |
|---|---:|---:|---:|---|
| A 保守 | 30（含 1 个 HOLD） | 12.02 GiB | 26.55 GiB | 只清重复 + 失败尝试 + 明确无依赖中间权重 |
| B 科研核心 | 25（+1 HOLD） | 13.84 GiB | 24.72 GiB | 保正式 RQ、Serving、关键基座与历史对照 |
| C 极限 | 6 | 27.28 GiB | 11.29 GiB | 只保可运行最小集与最新正式代表，明确丧失历史复跑 |

详细逐项名单见 `05_清理策略审查/plan_*.csv`，空间计算见 `storage_projection.json`。

## 6. 证据等级约定

- `EXISTS`：目录与权重文件在盘，且至少有一个独立元数据来源。
- `METADATA_ONLY`：`run.json` 有该 epoch 的训练/验证记录，但无实体。
- `PRUNED`：元数据明确记 `PRUNED_*` 且有 `freed_bytes > 0`。
- `MISSING`：元数据记 `RETAINED_*`/`PINNED_PARENT`，但实体找不到。
- `CORRUPT`：目录存在但权重文件不全。
- `DUPLICATE`：sha256 与其他实体完全一致。
- `UNKNOWN`：缺乏可判定字段，不做推测。

## 7. 明确边界

- 本轮**没有**删除、移动、重命名、覆盖任何权重或训练资产；没有执行 pruner、没有 Docker 清理、没有 Git GC。
- 未挂载 `docker.qcow2`，其文件级内容记为 UNKNOWN；仅通过 Docker API 统计镜像层。
- `/home/{lc,wsy,wy,jack,lhy,lyk,ncz}` 无读权限，未纳入。
- 所有“可加载性”结论只来自 `run.json` 的显式字段或 Serving 日志，本轮未实际加载模型验证。

## 8. 下一步

由独立审查 Agent 按 `02_模型检查点/checkpoint_inventory.csv` 与 `05_清理策略审查/plan_A_conservative.csv` 逐项复核，确认后由用户批准执行；执行前必须先修复本文 §3.1 与 §3.5 两个问题。

---

## 9. 第二轮扩展（2026-12-03）

范围从 ModelRouter 扩大到 `syy` 的整个 HOME（701.71 GiB / 113 万文件）。新增目录：

| 目录 | 内容 |
|---|---|
| `11_用户空间总览/` | 文件系统、一级目录、df/du 差异、存储核算 |
| `12_逐项目存储资产/` | 11 个项目索引 + 每项目独立清单 |
| `13_模型资产专项/` | ai-serving 6 个大模型 + 3 个基座 + 哈希 |
| `14_Docker与运行环境/` | 101 镜像、qcow2 分析、31 GiB 环境与重建证据 |
| `15_数据缓存与历史资产/` | 数据、缓存、benchmark、Git、重复 |
| `16_逐文件资产清单/` | ≥10 MB 文件 1,608 行，分 5 片 |
| `17_全用户空间清理预案/` | S1–S4 四档 + 100–500 GiB 可行性 |
| `18_完整核验与交接/` | 纠错、隐私、一致性、安全补丁、交接 |

结论摘要：**S1 可释放 13.36 GiB（零风险），S2 94.47 GiB，S3 296.63 GiB，S4 471.39 GiB（需停机）**；100/200 GiB 可行，300/400 需 Docker VM shrink，500 GiB 不可行。

## 10. 2026-12-03 方向纠正（最新）

- **ai-serving/models 全量冻结**，此前所有删除建议作废；
- checkpoint 目标改为 43 → **12 个实体**（含 KEV-V8-R11），释放 **20.755 GiB**；
- 只删权重/优化器 41 个文件，非二进制一律保留；
- 修正预算：S1 33.05 / S2 73.33 / S3 142.94 / S4 254.24 GiB；
- 执行白名单只认 `19_清理方向纠正与最终Checkpoint精简/` 下的三个文件。

详见 `../19_清理方向纠正与最终Checkpoint精简/README.md`。

## 11. 非 Checkpoint 资产（2026-12-03）

新增 `20_非Checkpoint资产清理执行方案/`，覆盖 Docker VM、Benchmark、Verifier 缓存、数据集、PCG、
MR-ALLDATA-PREP、虚拟环境、HF 缓存、serving tmp、回收站。

- 零风险可释放 **17.51 GiB**，含压缩 **27.60 GiB**，含 benchmark 归档 **50.10 GiB**，含 verifier **94.84 GiB**；
- Docker 宿主回收需停机 shrink，估算 100–140 GiB；
- `ai-serving/models` 269.3 GiB 永久排除；
- 采样时 `20261112-v9-model-only` benchmark 正在运行，相关资产已排除。
## 12. 执行完成后的最终档案结构（2026-12-03）

| 最终档案 | 位置 |
|---|---|
| 最终保护清单 | `19_/ai_serving_protection.csv`、`19_/keep_list.csv` |
| 科研资料归档 | `19_/research_archive/`、`02_模型检查点/`、`03_原始训练资料/`、`13_模型资产专项/` |
| 实际删除记录 | `19_/delete_weights_only.csv`（executable=EXECUTED）、`19_/execution_record_20261203.csv` |
| 压缩及恢复记录 | `20_/alldata_index_compression_manifest.csv`、`20_/data_compression_record.json`、`20_/benchmark_archive_record.json`、`20_/hf_deleted_revisions.csv` |
| 清理前后空间对照 | `20_/storage_before_after.json`、`20_/execution_record_20261203.csv` |
| 必要安全修复 | `18_完整核验与交接/security_patch/` |
| 未完成事项 | `20_/README.md` 第 7 节 |

已删除的过时目录：`11_用户空间总览`、`12_逐项目存储资产`、`15_数据缓存与历史资产`、
`16_逐文件资产清单`、`17_全用户空间清理预案`（S1–S4 已被 19/20 取代；其中唯一证据
——文件级清单与目录统计——已并入 `19_`/`20_` 的执行记录与 02 台账）。
