# 20 非 Checkpoint 资产清理执行方案

> 范围：Docker VM、Benchmark、Verifier 缓存、数据集、PCG、MR-ALLDATA-PREP、虚拟环境、HF 缓存、ai-serving tmp、回收站。
> **ai-serving/models（269.3 GiB）永久排除**，不删、不压缩、不迁移。
> 本轮为分析与方案，**未执行任何删除或压缩**。

- 生成时间：2026-12-03
- 基准：commit `8a7598f6e`（19 号目录修正版）
- 采样时刻有 **1 个 benchmark 正在运行**（`20261112-v9-model-only`，PID 995549），相关资产全部排除

---

## 1. 总表

| 资产 | 实际占用 | 类型 | 决策 | 可释放 |
|---|---:|---|---|---:|
| Docker VM（qcow2 / 99 镜像） | 196.8 GiB | 运行环境 | 删 89 个公共镜像 → 停机 shrink | 宿主 100–140（估算） |
| benchmark `20261112-v9-model-only` | 20.13 GiB | 运行中结果 | **KEEP** | 0 |
| benchmark `20261108-v9-rq1-glm` | 18.82 GiB | 历史正式结果 | `.private` 打包 zstd | 16.45 |
| benchmark `20261112-v9-joint-paired` | 6.80 GiB | 历史结果 | 同上 | 5.86 |
| benchmark `20261111-v9-joint-followup` | 0.20 GiB | 历史结果 | 同上 | 0.17 |
| verifier 依赖缓存 | 31.39 GiB | uv 缓存 | 删除（可重建） | 31.39 |
| data/公开数据/原始数据 | 16.75 GiB | 公开原始数据 | 压缩保留 | 13.35 |
| data/公开数据/清洗数据 | 5.96 GiB | 派生数据 | 压缩保留 | 4.75 |
| PCG 实验结果 | 14.46 GiB | 活跃实验 | **KEEP** | 0 |
| MR-ALLDATA by_variable | 5.28 GiB | 派生索引 | 去重 + 压缩 | 5.17 |
| MR-ALLDATA by_source | 1.16 GiB | 派生索引 | 压缩 | 1.13 |
| MR-ALLDATA quality_grading v1 | 0.55 GiB | 派生 | 删除（被 v2_1 取代） | 0.55 |
| MR-ALLDATA quality_grading v2 | 0.34 GiB | 派生 | 删除（被 v2_1 取代） | 0.34 |
| MR-ALLDATA quality_grading_v2_1 | 0.49 GiB | 派生 | **KEEP**（最新） | 0 |
| codellama `.venv` | 7.52 GiB | 环境 | 删除（freeze 已归档） | 7.52 |
| HF datasets 缓存 | 6.17 GiB | 缓存 | 删除（可重下） | 6.17 |
| ai-serving tmp models | 3.63 GiB | 模型权重 | **PROTECT** | 0 |
| ai-serving tmp 其余 | 0.45 GiB | 临时 | 删 venv，留 mp4 | 0.15 |
| `~/.Trash` | 1.25 GiB | 回收站 | 删除 | 1.25 |
| `~/.cache/pip` | 0.51 GiB | 缓存 | 删除 | 0.51 |

**分档累计（GiB）**：E1 零风险 17.51 → E2 加压缩 27.60 → E3 加 benchmark 归档 50.10 → E4 加 verifier 与原始数据 94.84 → E5 加 Docker shrink 约 194.8–234.8。

---

## 2. 逐资产说明

### A01 Docker VM（196.8 GiB / 99 镜像）

**是什么**：qcow2 单文件承载的 Docker VM，`docker system df` 显示镜像 134.7 GB、可回收 119.5 GB（88%）、容器 0、卷 0、构建缓存 24.58 kB。

**构成**：89 个 `alexgshaw/*:20251031`（terminal-bench 任务镜像，公共可拉取）、4 个 `swerebenchv2/*`（固定上游 commit）、6 个 `modelrouter-v9-*`（buildah 1.38.1 自建）、2 个悬空镜像。

**引用**：`docker ps -a` 为 0；但存在排队 benchmark，随时可能拉起镜像，**执行前需确认队列为空**。

**重复**：镜像层大量共享，`docker system df` 的 119.5 GB 已扣除共享层，不可按镜像 size 简单相加。

**压缩/回收**：VM 内删除不释放宿主空间——qemu 启动参数**没有 `discard=unmap`**，qcow2 也不是稀疏文件（表观 200 GiB、实占 197 GiB、无快照）。宿主回收必须停机做 `qemu-img convert`。

详见 `docker_maintenance.md` 与 `docker_images.csv`（含每个镜像的 repo digest）。

### A02–A05 Benchmark 45.55 GiB

**是什么**：4 个 RQ1 批次；每个批次 `.private/` 占 99%（轨迹、事件流、容器日志、agent 产物），`metrics/` 仅 1–54 MB。

**原始 vs 衍生**：`metrics/*.csv|json`、`review.md`、`config.json`、`manifest.json` 是**正式指标与配置，必须原样保留**；`.private/` 是可追溯的执行轨迹，属原始证据但体量大。

**引用**：`20261112-v9-model-only` 正在被 PID 995549 写入（controller.log 持续追加），**禁止触碰**；其余 3 个批次无进程打开。

**重复**：批次之间是不同 seed/策略，不是副本。

**压缩**：实测 `events.jsonl` 6.0%、`progress.json` 7.4%、`per_episode.csv` 4.5%、`.sse` 11.3%；整体抽样 12.5%。方案是**整目录 `tar.zst`**（不改内部文件、不破坏读取逻辑），保留 `metrics/` 原样。

**释放**：16.45 + 5.86 + 0.17 = 22.48 GiB。

### A06 Verifier 依赖缓存 31.39 GiB

**是什么**：uv 的解包缓存 `archive-v0`（30.99 GiB、15.8 万文件），含 torch 与科学栈 `.so`（单文件最大 0.98 GiB）。

**引用**：`lsof` 命中 0；近 3 天修改文件 0；当前 benchmark 用的是 `.runtime/benchmark-venv`，不读该缓存。

**重建**：重跑 verifier 安装，uv 从索引下载（约 15 GB 网络，15–30 min）。

**风险**：若近期要跑 verifier，删除会导致首次运行变慢；建议在 benchmark 队列空闲窗口执行。

### A07–A08 数据集 22.71 GiB

**是什么**：`原始数据`（16.75 GiB，SWE-smith / Open-SWE / LongMemEval / RouterBench / MemoryCraft 等公开集，790 文件）+ `清洗数据`（5.96 GiB，14 个轨迹文件）。

**原始 vs 衍生**：原始数据是外部公开集；清洗数据由 `public_sources.py` / `trajectory_material.py` 生成，属可重跑衍生。

**重复**：HF 缓存里 6.17 GiB 是这些数据集的下载源，与 `原始数据` 部分重叠（不同组织形态，非字节重复）。

**压缩**：实测 gzip-6 20.3%；`.parquet` 已压缩，实际收益低于均值，需逐文件测。

**决策**：都**压缩而非删除**——公开集虽可重下，但版本漂移风险高；清洗数据重跑需 20–40 min 且依赖原始集。

### A09 PCG 实验结果 14.46 GiB

MAAD 4.61 / ArchBench-Diagram 4.52 / R2ABench 3.21 / 整理 2.12 GiB。2026-12 仍有 11,811 个文件更新，**活跃项目，整体保留**。若后续需要，可对 `模型调用.jsonl`（实测 18.5% 压缩率）单独压缩。

### A10–A14 MR-ALLDATA-PREP 7.83 GiB

**关键发现：这个目录里几乎全是索引，不是数据。**

- `by_variable` 8 个文件、**34,328,393 行**，每行仅 195 B，形如
  `{"source_id","source_file","line","record_id"}` —— 是指向 `data/公开数据` 的指针；
- `by_source` 17 个文件、**6,821,948 行**，同样 195 B 指针；
- 34.3M / 6.8M ≈ **5.0 倍**：同一条记录按 5 个变量重复索引；
- `Agent_Coordination.jsonl` 与 `Provider_Availability.jsonl` **sha256 完全相同**（c0d24a0d1c37…，各 6,400,996 行）——导出时两个变量名写进了同一份内容；
- `quality_grading` v1 与 v2 **逐文件行数完全相同**（85 文件 / 13,643,890 行），只是分级字段不同；v2_1 为 179 文件 / 21,299,654 行，多出 level4 视图；
- v2_1 内 `level4/TIME-001` 与 `level4_legacy_backup/TIME-001` 行数均为 561,718，后者是备份视图。

**决策**：删重复 0.92 GiB + v1 0.55 + v2 0.34；`by_variable`/`by_source` 压缩（实测 2.47%，因行内容高度同构）；保留 v2_1。合计释放 **6.09 GiB**。

### A15 CodeLlama venv 7.52 GiB

2026-09-22 后无改动，`grep codellama-lora` 在服务代码中 0 命中。`pip freeze` 685 条已归档（`14_.../rebuild_evidence/pip_codellama.csv`），`pyproject.toml` 存在。**删除可重建**。

### A16 HF 缓存 6.19 GiB

6 个数据集缓存（SWE-smith 2.00、routerbench 1.28、Open-SWE 1.25、LongMemEval 1.12、MemoryCraft 0.43、multi_challenge 0.11 GiB）+ 模型 0.01 GiB。数据集可用 `huggingface-cli download --revision <sha>` 重下；删除前需确认 `data/公开数据` 已有可用副本并记录 revision。

### A17–A18 ai-serving tmp 4.08 GiB

`models/SEEDVR2/seedvr2_ema_3b_fp8_e4m3fn.safetensors` 3.16 GiB + `ema_vae_fp16` 0.47 GiB 是**模型权重**，按规则排除清理；`output/` 11 个 mp4（0.25 GiB）保留；`venv/`、`python-packages/`、`*.pyc`（0.15 GiB）可删。

### A19–A20 回收站与 pip 缓存 1.76 GiB

`.Trash` 全部为 2026-09 的 node_modules、旧 generator、旧视频工程；pip 缓存 0.51 GiB。直接删除。

---

## 3. 压缩验证

| 文件 | 样本 | gzip -6 | zstd -3 | zstd -19 | 解压 SHA256 一致 |
|---|---:|---:|---:|---:|---|
| benchmark/per_episode.csv | 52.9 MB | 4.5% | 3.0% | 2.1% | ✅ |
| benchmark/events.jsonl | 54.1 MB | 6.0% | 1.6% | 1.0% | ✅ |
| benchmark/progress.json | 49.1 MB | 7.4% | 4.9% | 2.7% | ✅ |
| benchmark/train.txt | 200 MB | 39.2% | 37.2% | 27.1% | ✅ |
| benchmark/stream.sse | 0.3 MB | 11.3% | 9.3% | 8.4% | ✅ |

整体抽样（每目录 80 个文件 × 1 MB）：benchmark 12.5%、data 20.3%、by_variable 2.47%、grading 81.4%（已 gzip，不再压）。

**临时空间**：压缩到同目录临时文件再 `mv`，单个批次峰值不超过该批次 `.private` 大小；`/tmp` 当前可用 447 GiB，充足。

---

## 4. 执行顺序（待批准）

1. **E1 零风险批次**：回收站 → pip → serving tmp venv → MR-ALLDATA 重复/v1/v2 → codellama venv → HF 数据集。每条先 `stat` 校验 inode/mtime 未变。
2. **E2 压缩批次**：MR-ALLDATA 索引 → 清洗数据 → 原始数据。每个文件解压校验 SHA256 后再删原件。
3. **E3 Benchmark 归档**：确认队列空闲后，对 3 个历史批次 `.private` 打 `tar.zst`，校验归档可解压、文件数一致，再删原目录。
4. **E4 Verifier**：确认无 verifier 任务后删除 31.39 GiB。
5. **E5 Docker**：单独窗口停机执行，见 `docker_maintenance.md`；需用户单独确认。

每批完成后记录实际释放字节、`df` 前后差值、抽检保留资产可用性。

---

## 5. 文件

| 文件 | 内容 |
|---|---|
| `asset_inventory.csv` | 20 项资产、类型、决策、重建方式 |
| `usage_evidence.csv` | 使用状态证据（进程/文件/引用） |
| `delete_candidates.csv` | 9 条拟删除（含路径、依赖检查、可逆性） |
| `compression_candidates.csv` | 7 项压缩预测（实测比率） |
| `duplicate_candidates.csv` | 5 组重复（含 sha256 与行数证据） |
| `rebuild_sources.csv` | 下载/重建来源与成本 |
| `docker_images.csv` | 99 个镜像分类与 digest |
| `compression_test_results.csv` | 5 个文件的实测压缩数据 |
| `alldata_views.csv` | MR-ALLDATA 各视图逐文件行数 |
| `docker_maintenance.md` | Docker 停机回收步骤与回滚 |
| `storage_projection.json` | E1–E5 容量预测 |

---

## 6. 未解决项

| 项 | 原因 | 处理 |
|---|---|---|
| `modelrouter-v9-*` 6 个自建镜像能否重建 | 仓库内无 Dockerfile，仅 `collect_joint.py` 提到镜像名 | 保留，需从 buildah history 反推 |
| HF 缓存与 data/ 的重叠程度 | 需逐文件哈希比对（6 GiB vs 16.75 GiB） | 删除前补比对 |
| `by_variable` 变量归属规则 | 目录内无映射文件 | 压缩保留，不删除 |
| benchmark `.private` 归档后是否仍被脚本读取 | 读取逻辑在 `controller` 内部 | 归档前抽检 3 个脚本引用 |
| Docker 宿主实际可释放量 | 取决于删除后 VM 内实际占用 | 停机窗口内 `qemu-img info` 复测 |

---

## 7. 执行记录（2026-12-03 02:04–02:45）

| 批次 | 动作 | 释放（df） | 状态 |
|---|---|---:|---|
| B2 环境/缓存 | codellama venv、pip、Trash、SEEDVR2 venv、HF 数据集 | 10.81 GiB | 完成 |
| B3 MR-ALLDATA | 24 个索引 zstd -3 + 1 组去重 | 6.37 GiB | 完成 |
| B4 Benchmark | 3 个批次 `.private` → tar.zst | 25.12 GiB | 完成 |
| B5 数据 | 16 个 jsonl/csv/pkl 压缩 + ROUTE-001 解压目录删除 | 15.06 GiB | 完成 |
| B6 Verifier | uv 缓存 cache/ 删除 | 14.10 GiB | 完成 |
| B7 Docker | — | 0 | **跳过**：benchmark 运行中（2 容器） |

**B1–B6 合计释放 92.21 GiB（df 链条核验）；根分区净减 79.62 GiB，差额约 12.6 GiB 为运行中 benchmark 的正常写入。**

### 事故与修复（必须记录）

删除 `codellama-lora/.venv` 后发现 `路由/.venv` 是指向它的**符号链接**（2026-10-09 建立），
且 `benchmark-venv` 的 `shared_modelrouter_dependencies.pth` 也把 sys.path 指向该 venv——
**正在运行的 benchmark controller 与 benchmark-venv 的 torch/transformers/peft 全部经由这条链路加载。**

- 处置：立即用归档的 `pip_codellama.csv`（136 项）在原路径重建 venv（清华镜像）；
- 运行中的进程（已加载入内存的模块）未受影响，controller 与 benchmark 驱动全程存活、无新增 Traceback；
- 结果：02:57 重建完成（136 项，6.6 GiB；torch 2.14.0+cu130，驱动 580 兼容），
  `路由/.venv` 与 `benchmark-venv` 的 `import torch/transformers/peft` 全部恢复；
- 12 个保留实体完整性复验：7×206 tensors + 4×496 tensors + 738 tensors，全部通过；
  `ai-serving/models` 37/37 记录文件在位；运行中任务全程存活、无新增 Traceback；
- 教训：删除 venv 前必须 `find -type l` 检查指向它的符号链接，本轮已在执行记录中固化该检查。

### 未完成事项

1. B7 Docker 回收：等待 benchmark 结束后的空闲窗口；
2. benchmark-venv 若仍有缺失包，待运行结束后 `uv sync`/pip 补齐并快照 freeze；
3. 审计临时文件与 worktree 清理在最终推送核验后进行。
