# 15 数据、缓存与历史资产

## 1. 数据

| 资产 | GiB | 类型 | 可重获取 | 说明 |
|---|---:|---|---|---|
| `路由/data/公开数据` | 23.3 | 公开数据集 | 是 | ROUTE/TRA 系列；含 `bench-release.tar.gz` 1.2 GiB 与解压副本 |
| `路由/our-project/results` | 46.3 | benchmark 产物 | **否（证据）** | 429,233 个文件，含 3,512+ trials |
| `Project-Code-Generation/实验结果` | 14.6 | 历史实验输出 | 否 | 47,736 个文件 |
| `ai-serving/tmp` | 4.1 | demo 临时 | 是 | seedvr2 demo 权重 3.2 GiB |

**公开数据不等于可删**：`data/公开数据` 里有清洗后的 `cleaned_trajectories.jsonl`（TRA-001 2.0 GiB、TRA-002 2.6 GiB），重新清洗要重跑 pipeline，成本远高于 23 GiB 的存储成本。所以它进 S3（需确认版本可复现），不进 S1。

## 2. 缓存

| 路径 | GiB | 可重建 | 重建成本 |
|---|---:|---|---|
| `.cache/huggingface` | 6.2 | 是 | 下载 6 GB，约 1 小时（12.8 Mbps） |
| `.cache/pip` | 0.5 | 是 | 按需重下 |
| `.cache/rea-video` | 0.2 | 是 | — |
| `.cache/nvidia` / `vllm` / `flashinfer` | 0.08 | 是 | 首次运行自动生成 |
| `.npm` / `.docker` | 0.0001 | 是 | — |
| `.Trash` | 1.2 | — | 回收站 |

无 conda、无 Cargo 缓存、无 ModelScope 缓存、无 `.ollama` 模型（ollama 服务在跑但模型目录不在 HOME）。

## 3. Benchmark 产物

| 批次 | 路径 | 性质 |
|---|---|---|
| `20261108-v9-rq1-glm` | `results/benchmark/rq1/terminal-bench-2.0/` | 正式 RQ1（seed42） |
| `20261111-v9-joint-followup` | 同上 | 正式联合（seed43） |
| `20261112-v9-model-only` | 同上 | 续跑 |
| `20261112-v9-joint-paired` | 同上 | 续跑 |

这些是论文证据，**不可重跑复现**（API 计费、外部模型版本会变）。任何删除都必须先做完整归档（原始 trial、metrics、review），归档方案见 `17_全用户空间清理预案/execution_prerequisites.md` P1-7。

## 4. Git 资产

| 仓库 | .git 大小 | 分支 | 未提交 |
|---|---:|---|---:|
| `路由/external/kev` | 110 MB | main | 2 |
| `ai-serving/runtime/llama.cpp` | 37 MB | master | 0 |
| `ai-serving/runtime/ComfyUI` | 13 MB | master | 1 |
| `路由/external/laya` | 6.9 MB | main | 1 |
| `ai-serving/services/drama3-studio` | 1.6 MB | main | 15 |
| `ai-serving/services/breeze-tts` | 0.4 MB | main | 0 |

合计约 **170 MB**，无 Git LFS，无 worktree。**未提交改动必须保护**（drama3-studio 15 项、路由/external/kev 2 项）。

## 5. 重复资产

| 组 | 类型 | GiB | 证据 |
|---|---|---:|---|
| DG001 | 精确重复 checkpoint | 0.78 | sha256 相同 |
| HEUR-01 | 同名同大小权重 | 见 `13_模型资产专项/model_duplicate_groups.csv` | 启发式，待哈希确认 |

模型层面的精确重复很少——43 个 checkpoint 只有 1 组重复，说明历史训练确实每个版本都不同。

## 6. 结论

- 数据与 benchmark 合计 **69.6 GiB**，是"可归档但不该轻易删"的一类；
- 缓存 **7 GiB** 是 S1 里最干净的部分；
- Git 只有 170 MB，动它没有意义（且本轮禁止 GC）。
