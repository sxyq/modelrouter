# 13 模型资产专项

## 1. 总览

| 模型 | 实际占用 GiB | 文件数 | 当前用途 | 保留类 | 可回收 |
|---|---:|---:|---|---|---:|
| MiniMax-H3 | 198.9 | 24 | video 服务（默认 ref2va 变体） | PARTIAL_KEEP | ~123 |
| Krea-2 | 33.4 | 4 | **无任何引用** | REBUILDABLE_DROP | 33.4 |
| Drama3 | 22.4 | 29 | drama3-studio 服务 | KEEP | 0 |
| TripoSG | 7.4 | 9 | 仅 runtime 脚本，无进程 | REBUILDABLE_DROP | 7.4 |
| Breeze-TTS-2 | 7.2 | 52 | video / drama3 UI 引用 | KEEP | 0 |
| Qwen-Image-2.1-LoRAs | 0.1 | 1 | image 服务 LoRA | KEEP | 0 |
| `路由/models/laya-421m` | 0.8 | 38 | Serving + 全部 Laya 训练基座 | KEEP | 0 |
| `路由/models/kev-4b-adapter` | 0.13 | — | Serving Kev | KEEP | 0 |
| `路由/models/qwen3.5-4b-base` | 8.7 | 42 | Kev 共享基座（mmap） | KEEP | 0 |
| **合计** | **279.0** | — | | | **~164** |

训练 checkpoint（43 个、38.57 GiB）不在此表，见 `../02_模型检查点/`。

## 2. 用途证据

| 模型 | 证据 |
|---|---|
| MiniMax-H3 | `services/video/start_h3_ref2va_a6000.sh` 指定 `minimax_h3_ref2va_pruned_int8_convrot.safetensors` + `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` + `minimax_h3_video_vae_fp16.safetensors`；`--model-path` 指向 HF 缓存快照 |
| Krea-2 | 在 `services/`、`configs/` 下 grep `Krea`、`krea` **零命中**；无进程打开 |
| Drama3 | `services/drama3-studio` 转换/推理工具链；UI 服务 PID 2403657 运行中 |
| TripoSG | 仅 `runtime/TripoSG/**` 推理脚本，无 service 入口、无进程 |
| Breeze-TTS-2 | `services/video/h3_ref2va_gateway.py`、`drama3-studio/ui/*` 引用 |
| Qwen-Image-2.1 | `services/image/server.py`、`model_manager.py` |

## 3. MiniMax-H3 逐文件

| 文件 | 逻辑 GiB | 实际 GiB | 默认变体是否使用 |
|---|---:|---:|---|
| `diffusion_models/minimax_h3_fl2va_bf16.safetensors` | 61.7 | 4.8（稀疏） | 否 |
| `text_encoders/qwen3vl_32b_minimax_h3_bf16.safetensors` | 48.0 | 48.0 | 否（用 int8） |
| `diffusion_models/minimax_h3_fl2va_int8_convrot.safetensors` | 31.7 | 31.7 | 否 |
| `text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors` | 25.3 | 25.3 | **是** |
| `diffusion_models/minimax_h3_image_pruned_int8_convrot.safetensors` | 19.5 | 19.5 | 待确认（image 变体） |
| `diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors` | 19.5 | 19.5 | **是** |
| `diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors` | 19.5 | 19.5 | 否（fl2va 变体才用） |
| `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | 14.6 | 14.6 | 否 |
| `text_encoders/qwen3.5_9b_w4a8_gptq.safetensors` | 6.8 | 6.8 | 否 |
| `vae/minimax_h3_video_vae_fp16.safetensors` | 4.9 | 4.9 | **是** |
| `vae/minimax_h3_video_vae_int8_convrot.safetensors` | 2.6 | 2.6 | 否 |

**默认变体（ref2va）实际只需要 19.5 + 25.3 + 4.9 + audio vae ≈ 50 GiB**，其余约 148 GiB 是备选精度/备选任务变体。
其中 `fl2va_bf16` 虽然表观 61.7 GiB，实际只占 4.8 GiB（稀疏），删它收益很小，不宜作为主要目标。

可释放（不含 image 变体，因其归属待确认）：**48.0 + 31.7 + 19.5 + 14.6 + 6.8 + 2.6 = 123.2 GiB**。

## 4. 可重下载性

- MiniMax-H3：`--model-path` 指向 `~/.cache/huggingface/hub/models--MiniMaxAI--MiniMax-H3/snapshots/42ed227e...`，说明原始仓库可再拉取；但本地这些 `*_int8_convrot`、`*_pruned`、`nvfp4_awq` **是自转换产物**，重下只能拿到 bf16 原版，重新量化需要 GPU 与时间。这一点必须写进方案风险。
- Krea-2、Drama3、TripoSG、Breeze-TTS-2：来源记录缺失（`model_download_sources.csv` 中为 UNKNOWN/LIKELY），删除前应先确认 HF 仓库名。
- `laya-421m`、`qwen3.5-4b-base`：公开基座，可重下载，但版本对齐要核对哈希。

## 5. 哈希

`model_file_hashes/ai_serving.csv`：**37 个文件、326.17 GiB，全部完成 SHA-256**（单线程 + idle I/O，1037 s）。
`model_file_hashes/modelrouter.csv`：43 个 checkpoint 实体的哈希（复用上一轮结果，含复合哈希）。

**结论：37 个模型权重 **0 组字节级重复**。同名同大小的只有 1 组（两个 19.5 GiB 变体），哈希不同，属于不同精度/任务变体而非副本。

## 6. 结论

1. **Krea-2（33.4 GiB）+ TripoSG（7.4 GiB）零引用，是最干净的回收项。**
2. **MiniMax-H3 有 123 GiB 是备选精度/变体**，但属于"自转换产物"，删了要重跑量化，属 S3 而非 S1。
3. Drama3 / Breeze / Qwen-Image 均在服务链路上，不动。
4. 训练 checkpoint 与模型基座合计只占 48 GiB，**不是空间主要矛盾**。
