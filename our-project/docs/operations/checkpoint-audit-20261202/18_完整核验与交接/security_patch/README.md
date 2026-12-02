# 自动裁剪安全修复（补丁 + 隔离测试）

> 状态：**补丁已生成并通过隔离测试，未部署、未合并。**生产策略未改。

## 1. 修的是什么

| 问题 | 位置 | 原行为 | 修复后 |
|---|---|---|---|
| 低磁盘预检真实删除 | `checkpoint_disk.py` `pre_run_disk_check()` | `two_phase_cleanup(..., dry_run=False)`，12.7% free 时直接删 | `dry_run=True`，只出计划；状态改为 `STOPPED_DISK_LOW_SPACE_REQUIRES_CONFIRMATION` |
| Serving 权重无保护 | `is_mandatory_checkpoint()` | 只保护 running / pinned / old core / new core / global best | 新增 `serving_pinned` / `benchmark_pinned` 两个集合判定 |
| dry-run 覆盖清单 | `checkpoint_inventory_and_pruner.py` `main()` | 无 `--execute` 也写 `--out-manifest` | 本轮只在报告中记录，补丁暂未包含（涉及 CLI 参数变更） |

## 2. 补丁

文件：`checkpoint_disk_safety.patch`（22 行）

```diff
@@ is_mandatory_checkpoint
+    serving_pinned = getattr(manager, "serving_pinned", None) or set()
+    benchmark_pinned = getattr(manager, "benchmark_pinned", None) or set()
+    if cid in serving_pinned:
+        return True, "protected_serving_weight"
+    if cid in benchmark_pinned:
+        return True, "protected_formal_benchmark_weight"

@@ pre_run_disk_check
-        cleanup_result = manager.two_phase_cleanup(..., dry_run=False)
+        cleanup_result = manager.two_phase_cleanup(..., dry_run=True)

-        status = "STOPPED_DISK_LOW_SPACE"
+        status = "STOPPED_DISK_LOW_SPACE_REQUIRES_CONFIRMATION"
```

## 3. 隔离测试

`test_checkpoint_safety.py` 不从包内 import（避免 torch/transformers/CUDA），而是用 AST 从**打过补丁的源码**中抽出这两个函数，用 stub manager 执行。真实调用了 patch 后的代码路径。

运行：

```bash
python3 test_checkpoint_safety.py patched_checkpoint_disk.py
```

结果（`test_output.txt`）：

```
PASS serving weight protected despite PRUNED label  [protected_serving_weight]
PASS benchmark entity protected  [protected_formal_benchmark_weight]
PASS old core pool protected  [protected_old_core_pool]
PASS cleanup invoked in dry_run mode only  [dry_run_flags=[True]]
PASS run not allowed under 12.7% free  [STOPPED_DISK_LOW_SPACE_REQUIRES_CONFIRMATION]
PASS status requires explicit confirmation  [STOPPED_DISK_LOW_SPACE_REQUIRES_CONFIRMATION]
PASS no dry_run=False in patched functions
{"total": 7, "failed": 0, "result": "PASS"}
```

测试场景用的是真实环境参数：`free_pct=12.7`、`stop_pct=20`、`stop_bytes=200 GiB`、`estimated_peak=1.69 GiB`。

## 4. 没做的部分

- 未在真实项目 venv 中跑集成测试（需要 import `checkpoint_inventory` 全链路，会拉起 torch，属高负载，本轮禁止）；
- 未实现 `manage.py cleanup --execute --plan <file>` 的白名单执行器（补丁里的注释是设计意图，不是已实现代码）；
- 未修改 `checkpoint_inventory_and_pruner.py` 的 manifest 写入行为；
- 未部署到 A6000。

## 5. 上线前置

1. 在项目 venv 里跑现有单测，确认 `two_phase_cleanup(dry_run=True)` 返回值结构与调用方兼容；
2. `serving_pinned` 需要由启动脚本从 `serving_dependencies.json` 注入，或在 `CheckpointRetentionManager.__init__` 增加参数默认读文件；
3. 预检返回 `STOPPED_DISK_LOW_SPACE_REQUIRES_CONFIRMATION` 后，训练入口需要把这当成"可继续但需确认"而非"直接崩溃"，否则会误伤正常训练。
