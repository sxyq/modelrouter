# 执行前置条件（execution_prerequisites）

本文件是所有清理方案生效前必须满足的硬条件。**本轮不执行任何一条。**

## P0 · 阻断级（不满足不得删任何东西）

### 1. 关闭"低磁盘预检自动真删"

`checkpoint_disk.py` L462–L470 当前行为：

```python
needs_cleanup = (... or before["stop_triggered"] or projected_free_pct < stop_free_pct)
if needs_cleanup:
    cleanup_result = manager.two_phase_cleanup(..., dry_run=False)
```

当前 free 12.7% < 20%，任何一次训练启动都会触发真实删除。
修复：改为 `dry_run=True` + 返回 `allowed=False`，真实清理必须由显式命令触发。

### 2. Serving 权重进入强制保护

`is_mandatory_checkpoint()` 需增加：

```python
if cid in SERVING_PINNED:  # 从 serving_dependencies.json 读取
    return True, "protected_serving"
```

否则 `F05-e01`（标签 `PRUNED_LOW_SCORE`）会被判为可删。

### 3. 清理脚本改为白名单

禁止 `shutil.rmtree` 递归目录；改为逐文件路径白名单 + `os.unlink`，并校验路径前缀属于 `runs/*/checkpoints/*`。

### 4. dry-run 不得写清单

`main()` 在无 `--execute` 时仍覆盖 `--out-manifest`。改为 dry-run 写 `*.dryrun.json`。

## P1 · 执行级

### 5. 快照与回滚

- 删除前记录目标 inode、大小、mtime、sha256 到 `deletion_manifest.json`；
- 保留 7 天 `.trash/` 冷却（仅 checkpoint，不含 Docker）；
- 提供 `restore.sh`（从 `.trash` 硬链接回原位）。

### 6. 校验空闲窗口

- Docker VM 操作前：`docker ps` 必须为 0 容器；
- 训练清理前：`nvidia-smi` 无 compute 进程、`pgrep -f train` 为空。

### 7. 归档完成确认

S3 的 benchmark 产物（46.3 GiB）与 checkpoint 元数据必须先归档：

- `run.json` / `epoch_metrics.json` / `checkpoint_manifest.json` 已入 Git；
- 原始 trial 目录有独立校验和；
- 归档路径不在待删目录内。

## P2 · 验证级

### 8. 逐项复核

每个 `plan_*.csv` 的 `action=DROP` 行，须由独立 Agent 对照 `02_模型检查点/checkpoint_inventory.csv` 与 `13_模型资产专项/model_inventory.csv` 打勾，签字后方可执行。

### 9. 执行后校验

```bash
# 空间
df -B1 /
# 服务
curl -s localhost:8000/health
# 权重完整性
sha256sum -c checkpoint_manifest.sha256  # 仅保留项
```

## P3 · 禁止事项

- 不使用 `rm -rf`、`find -delete`、目录级通配符；
- 不删除 `<HOME>` 以外任何路径；
- 不碰 `docker system prune`（本轮范围）；
- 不做 `git gc` / `git push --force`；
- 不在 VM 运行时做 `qemu-img convert`。

## 满足度自检表

| 条件 | 当前状态 |
|---|---|
| P0-1 预检修复 | ❌ 未修复（本轮只给补丁） |
| P0-2 Serving 保护 | ❌ 未修复 |
| P0-3 白名单脚本 | ❌ 未实现 |
| P0-4 dry-run 隔离 | ❌ 未修复 |
| P1-5 快照机制 | ❌ 未建立 |
| P1-6 空闲窗口 | ✅ 当前 0 容器、GPU 空闲 1207 MB |
| P1-7 归档 | ⚠️ 部分（参数已入 Git，trial 原始件未校验） |
| P2-8 独立复核 | ⏳ 待审查 Agent |
| P2-9 执行后校验 | — 未执行 |
