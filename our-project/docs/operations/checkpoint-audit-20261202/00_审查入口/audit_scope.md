# 审计范围与方法（audit_scope）

## 1. 时间与主机

| 项 | 值 |
|---|---|
| 审计窗口 | 2026-12-02 23:33 – 2026-12-03 00:05 (Asia/Shanghai) |
| 主机 | A6000 `<A6000_HOSTNAME>`，<A6000_HOST>，RTX A6000 48G / 80C / 376G |
| 连接方式 | 运维专用 SSH 公钥（细节不公开） |
| 本地 | MacBook Air，仓库 `<LOCAL_HOME>/Desktop/Project/路由` |
| 网络前提 | 2026-12-02 22:20 已由用户授权完成校园网认证（联通），出网正常 |

## 2. 扫描根目录

| 路径 | 深度 | 说明 |
|---|---|---|
| `<PROJECT_ROOT>/models` | 全量 walk | 原始模型、共享基座、导入 Adapter |
| `<PROJECT_ROOT>/runs` | 全量 walk | 训练 Run、checkpoint、恢复点、日志 |
| `<PROJECT_ROOT>/our-project/results` | 全量 walk | benchmark 产物、迭代结果、评估证据 |
| `<PROJECT_ROOT>/data` | 仅顶层体积 | 公开数据，可重下载 |
| `<PROJECT_ROOT>/.runtime` | 仅顶层体积 + Docker API | Docker VM、verifier 依赖缓存 |
| `<PROJECT_ROOT>/external` | 仅顶层体积 | 第三方 benchmark 源码 |

## 3. 明确未覆盖

| 对象 | 原因 | 影响 |
|---|---|---|
| `/home/<OTHER_USER_1..7>` | 当前账号无读权限 | `du` 与 `df` 差额约 1.6 TiB 属他人数据，不计入本项目 |
| `docker.qcow2` 内部文件 | 197 GiB 单一 qcow2，VM 正在运行；未挂载，避免影响 benchmark 环境 | 只能按 Docker API 统计镜像层 |
| `<SERVING_ROOT>/models` | 非 ModelRouter 训练产物（269 GiB，MiniMax-H3 等） | 仅在依赖报告中区分“Serving 与本项目无关的模型” |
| Git 历史对象库 | 未做 `git gc`/对象审计（禁止） | 仓库体积不影响磁盘清理判断 |

## 4. 方法

1. **只读扫描**：Python `os.walk` + `lstat`，记录 `st_size` 与 `st_blocks*512`，跳过符号链接目标，不做任何写入。
2. **哈希**：仅对权重文件（`.safetensors/.bin/.pt/.pth/.ckpt/.gguf`）计算完整 SHA-256，单线程、`ionice -c3 nice -n 19`，总读取 38.6 GiB，用时 154 s，平均约 240 MiB/s。
3. **元数据**：读取每个实体及其上溯 3 层的 `run.json` / `epoch_metrics.json` / `checkpoint_manifest.json` / `training_args.json` / `trainer_state.json` / `adapter_config.json` / `recovery_state.json` / `cursor.json` / `resume_state.json` / `config.json`。
4. **运行索引**：对 129 个含 `run.json` 或 `train_report.json` 的目录提取参数与 254 条 epoch 历史。
5. **现状核验**：`df -B1`、`ps`、`/health`、`lsof -p`、`server.log`、Docker API（`images/ps/system df`）。
6. **源码静态审查**：通读 `checkpoint_retention.py`、`checkpoint_policy.py`、`checkpoint_disk.py`、`checkpoint_inventory_and_pruner.py`、`checkpoint_writer.py`、`checkpoint_identity.py`，**未执行**任何含删除函数的入口。

## 5. 安全约束执行情况

| 约束 | 执行情况 |
|---|---|
| 禁止删除/移动/覆盖 | 全程只读；`rm` 仅用于本轮自建的 `/tmp` 临时包 |
| 禁止自动裁剪/缓存/Docker 清理/GC | 未执行 pruner、`two_phase_cleanup`、`docker system prune`、`git gc` |
| 不启动训练 | 未启动 |
| 不修改 Serving | 未重启、未改配置；仅读 `/health` 与 `lsof` |
| 不修改原始报告/配置 | 仅在 `our-project/docs/operations/` 下新增目录 |
| 控制 I/O | 哈希单线程 + idle IO 优先级；扫描 431k 文件耗时约 2 分钟 |

## 6. 统计口径

- 体积同时给 **logical bytes**（`st_size`）与 **allocated bytes**（`st_blocks*512`）；本轮两者几乎一致（差值 < 0.01%），无稀疏文件。
- 实体权重合计 41,412,346,248 B，与 `du` 对 `models`+`runs` 的结果一致。
- 不含 `/data`、`ai-serving`、其他用户目录。
- “400 GB”口径无法用任何单一边界复现，解释见 `../01_存储资产/disk_summary.json` 的 `explain_400gb`。
