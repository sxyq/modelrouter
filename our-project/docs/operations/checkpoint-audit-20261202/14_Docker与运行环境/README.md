# 14 Docker 与运行环境

## 1. Docker（VM 内）

| 项 | 值 |
|---|---:|
| 镜像 | 101 |
| 镜像总大小 | 134.7 GB |
| 可回收 | 119.5 GB（88%） |
| 容器 | 0 |
| Volume | 0 |
| Build Cache | 3 条 / 24.58 kB |

- `docker_images.csv`：101 行，含 repository / tag / image_id / created / size / shared / unique
- `docker_layers.csv`：99 个唯一 image id 的层数、首层 digest、字节数
- `docker_build_cache.csv`：构建缓存

三族镜像：

| 族 | 用途 | 可重建方式 |
|---|---|---|
| `alexgshaw/*` | Terminal-Bench 任务环境（80+） | registry 拉取或 Dockerfile |
| `swerebenchv2/*` | SWE-bench 环境（4） | 重建 |
| `modelrouter-v9-*` | 自建训练/评测镜像（8） | 项目内 Dockerfile |

**共享层很多**：`alexgshaw/*` 共享 117.3 MB，`swerebenchv2/*` 共享 1.8–4.7 GB。清单里的 SIZE 不能直接相加。

## 2. 虚拟机

见 `qcow2_storage_analysis.md`。要点：

- 虚拟 200 GiB / 文件 197 GiB，**非稀疏，无快照**
- qemu 启动**没有 discard**，VM 内删文件宿主不释放
- 宿主回收必须停机 + shrink（路径 A/B），或重构为宿主 Docker（路径 C）

`virtual_machine_inventory.csv` 为机器可读版。

## 3. 运行环境

| 环境 | GiB | 服务于 | 可重建 |
|---|---:|---|---|
| `ai-serving/env/video` | 9.7 | video 服务（运行中） | 是 |
| `codellama-lora/.venv` | 7.5 | 训练工程（无进程） | 是 |
| `ai-serving/env/breeze-tts` | 7.6 | TTS | 是 |
| `ai-serving/env/drama3-studio` | 7.3 | drama3 UI（运行中） | 是 |
| `ai-serving/env/image` | 5.7 | image 服务（运行中） | 是 |
| `ai-serving/env/comfyui-deps` | 0.5 | ComfyUI 依赖 | 是 |
| `Project-Code-Generation/.../.venv` | 0.68 | PCG | 是 |
| `路由/.runtime/benchmark-venv` | 0.19 | benchmark | 是 |
| `jinghe-bridge/work/browser-env` | 0.15 | 浏览器自动化 | 是 |

合计约 **31.4 GiB**。运行中服务使用的 30.3 GiB 不可删；静止项目的 venv（约 8.4 GiB）可重建。

重建依据见 `environment_dependencies.json` 与 `rebuild_evidence/README.md`。

## 4. 结论

- Docker 是最大的单点（134.7 GB），但**不重启 VM 就等于零**。
- 环境 31.4 GiB，其中 22.9 GiB 属于运行中服务，只有约 8.4 GiB 可动。
- 本轮不动任何容器、镜像、VM。
