# 验证报告

## 1. 审计过程验证

| 检查 | 方法 | 结果 |
|---|---|---|
| 扫描完整性 | `os.walk` 三根目录，统计 431,144 文件 | 通过 |
| 权重哈希 | 59 个权重文件逐个 SHA-256，38.6 GiB，154 s | 通过 |
| 台账行数 | 43 个实体，41 字段 | 通过 |
| CSV 可解析 | Python `csv.DictReader` 全量读取 | 通过 |
| 依赖映射 | 4 个 benchmark 批次的 `model_entities.json` 逐条对照 | 通过 |
| Serving 依赖 | `/health` + `lsof -p 327621` + `server.log` | 通过 |
| 保留逻辑 | 静态阅读 6 个模块，未执行任何删除函数 | 通过 |

## 2. 未删除任何资产的证据

| 时间点 | 文件系统 Used (bytes) | Available (bytes) |
|---|---:|---:|
| 2026-12-02 23:39（审计开始） | 3,105,617,264,640 | 480,574,889,984 |
| 2026-12-03 00:18（审计结束） | 3,105,616,318,464 | 480,575,836,160 |

Used 反而**减少 946,176 B**（系统日志轮转等正常波动），Available 增加 946,176 B。**没有发生批量删除。**

权重文件复查：

```
find models runs -name "*.safetensors" -o -name "*.pt"  →  60 个文件 / 41,412,948,929 B
```

与审计开始时一致（60 个，差异来自 <1 MiB 的 `head.pt` 被台账的实体阈值排除）。

本轮未调用：`two_phase_cleanup()`、`checkpoint_inventory_and_pruner.py`、`docker system prune`、`git gc`、`rm -rf`（仅清理自建 `/tmp/audit_small.tgz` 与本地临时脚本）。

## 3. 数据自洽性检查

| 检查 | 结果 |
|---|---|
| `checkpoint_inventory` 体积合计 vs `du` | 41,412,346,248 B ≈ models + runs 中的权重，一致 |
| 重复组 sha256 两两相等 | DG001 两条成员哈希相同，通过 |
| `historical_missing` 与实体去重 | 234 条均无对应实体，通过 |
| `run_index` 行数 vs `training_research.json` 口径 | 129 vs 文档 125（差 4 个 `checkpoint_latest`/失败尝试子目录），已注明 |
| `serving_dependencies` 路径存在性 | 3 条路径均 `test -e` 通过 |

## 4. 已知不一致（保留原样，不修改）

1. `F05-e01`：`retention_status=PRUNED_LOW_SCORE` 但实体存在且在线服务。
2. 4 个 `P0_*` 节点：`RETAINED_TOP_K` + `weights_saved=true`，实体缺失。
3. `V9_LAYA_STEP_007/008`：`run.json` 的 history 缺 `checkpoint_id`，台账用目录名补。
4. `training_research.json` 快照时间 2026-10-27，早于 V9 GLM 训练，故其 `counts` 不含 11-08/11-11 实体。
5. 服务器无 `.git`，无法核对服务器源码与任一次训练的对应关系。

## 5. 结论

数据可用，结论可复核；但“可复现”只到元数据层，未到源码与数据哈希层。
