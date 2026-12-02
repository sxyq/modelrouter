# 12 逐项目存储资产

## 1. 项目索引

| key | 项目 | 路径 | 实际占用 GiB |
|---|---|---|---:|
| `ai-serving` | AI Serving 平台 | `ai-serving` | 306.6 |
| `modelrouter` | ModelRouter 研究 | `路由` | 350.1 |
| `pcg` | Project-Code-Generation | `Project-Code-Generation` | 16.5 |
| `codellama` | CodeLlama LoRA 微调 | `codellama-lora` | 8.1 |
| `bridge` | 桥梁视觉 | `bridge-component-study` | 3.6 |
| `jinghe` | 泾河桥接工程 | `jinghe-bridge` | 3.4 |
| `mengoo` | Wine 运行时 | `mengoo` | 1.5 |
| `hy4` | PCG HY4 分支 | `Project-Code-Generation-hy4` | 1.5 |
| `home-cache` | 用户缓存 | `.cache` | 7.0 |
| `trash` | 回收站 | `.Trash` | 1.2 |
| `local` | 用户级安装 | `.local` | 1.1 |

`project_index.csv` 为机器可读版；`project_dependency_map.json` 记录项目间依赖。

## 2. 每个项目目录里有什么

每个项目子目录固定包含：

| 文件 | 内容 |
|---|---|
| `README.md` | 项目用途、占用、构成摘要 |
| `directory_inventory.csv` | 前 60 个目录的 logical/allocated/files/mtime |
| `large_assets.csv` | 前 50 个 ≥100 MB 文件 |
| `usage_evidence.json` | 当前是否在用、证据类型 |
| `cleanup_candidates.csv` | 候选清单（最终判定在 17 号目录） |

## 3. 三个大项目的结构

### 3.1 ai-serving（306.6 GiB）

```
models/   269.3  ← MiniMax-H3 198.9, Krea-2 33.4, Drama3 22.4, TripoSG 7.4, Breeze-TTS 7.2
env/       30.5  ← video 9.7 / breeze-tts 7.6 / drama3-studio 7.3 / image 5.7
tmp/        4.1  ← seedvr demo
runtime/    1.1
logs/       0.7
```

### 3.2 路由（350.1 GiB）

```
.runtime/       229.8  ← docker-vm 196.8（qcow2）, verifier-dependencies 31.4
our-project/     46.6  ← results/benchmark 46.3（42.9 万小文件）
runs/            39.5  ← 129 个 Run、43 个 checkpoint 实体
data/            23.3  ← 公开数据集
models/           9.6  ← laya/kev/qwen 基座
external/         1.3
```

### 3.3 Project-Code-Generation（16.5 GiB）

```
实验结果/  14.6  ← 47,736 个文件的历史实验输出
研究资源/   0.8
其余        1.1
```

## 4. 活动性判断

| 项目 | 最近活动 | 判断 |
|---|---|---|
| ai-serving | 服务进程运行中（image 8011 / video 8189 / drama3 UI 8879） | **活动** |
| modelrouter | Serving :8000 运行 33 天；benchmark 有写入 | **活动** |
| pcg | 无进程；文件 mtime 多为历史 | 静止 |
| codellama | 无进程 | 静止 |
| bridge / jinghe | 无进程 | 静止 |
| mengoo / hy4 | 无进程 | 静止 |

"静止"不等于"可删"——需 `17_全用户空间清理预案/hold_for_review.csv` 中逐项确认。
