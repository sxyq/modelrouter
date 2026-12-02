# 环境重建证据

## 1. 结论

五个主要环境都能给出**精确到版本**的依赖清单（`pip freeze` 快照，共 685 条），但只有两个存在项目自带的 requirements 文件。也就是说：**"可重建"成立，但重建脚本要自己写。**

## 2. 逐环境

| 环境 | GiB | 自带清单 | 快照 | 服务中 |
|---|---:|---|---|---|
| `ai-serving/env/video` | 9.7 | **无** | `pip_video.csv`（235 包） | 是（8189） |
| `ai-serving/env/breeze-tts` | 7.6 | `requirements.txt` | `pip_breeze-tts.csv`（104 包） | 否 |
| `ai-serving/env/drama3-studio` | 7.3 | `requirements-linux.txt` 等 3 份 | `pip_drama3-studio.csv`（136 包） | 是（8879） |
| `ai-serving/env/image` | 5.7 | **无** | `pip_image.csv`（72 包） | 是（8011） |
| `codellama-lora/.venv` | 7.5 | LLaMA-Factory `pyproject.toml` + `requirements/` | `pip_codellama.csv`（137 包） | 否 |

## 3. 重建成本估算

以 `video` 为例（235 包）：

- 网络：约 3–5 GB wheel，按当前 12.8 Mbps 实测带宽约 **40–60 分钟**；
- 磁盘：新建 venv 约 9–10 GiB（旧环境可先删）；
- 风险：`torch` / `flash-attn` / `xformers` 这类包需要匹配 CUDA 版本，`pip freeze` 不含 CUDA 编译参数，可能需试错 1–2 次。

## 4. 不可重建的部分

- `ai-serving/env/video` 与 `image` 没有 requirements 文件，`pip freeze` 是**事后快照**，若存在本地 `-e` 安装或私有 wheel，快照里只有路径，无法还原源；
- `codellama-lora` 的 LLaMA-Factory 是 git 克隆（有 `.git`），可还原；
- 任何依赖系统 CUDA toolkit 的编译产物（如 `flash-attn`）重建需 GPU 空闲窗口。

## 5. 建议

1. 把 5 份 `pip_*.csv` 转为 `requirements-lock.txt` 存回各自 service 目录（本轮不做，属代码变更）；
2. 删除任何环境前，先在一台空目录里按快照试装一次，通过再删；
3. 运行中服务的 4 个环境（video/image/drama3-studio + breeze 若有依赖）**不在可删范围**。

## 6. 文件

```
pip_video.csv         235 行
pip_image.csv          72 行
pip_drama3-studio.csv 136 行
pip_breeze-tts.csv    104 行
pip_codellama.csv     137 行
```
