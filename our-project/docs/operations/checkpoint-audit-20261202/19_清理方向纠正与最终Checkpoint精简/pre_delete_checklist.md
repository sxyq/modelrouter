# 执行前复核清单

> 本清单在获得用户批准后、实际删除前逐项执行。任一项不通过即中止该批次。
> 删除对象只有 `delete_weights_only.csv` 的 41 行，逐条 `unlink`，禁止 `rm -rf`、禁止目录递归。

## 0. 环境冻结

- [ ] 确认无训练任务在跑：`pgrep -af "train|torchrun|modelrouter"` 为空；
- [ ] 确认 Serving 未加载待删实体：`lsof -n -P | grep -E "safetensors|head.pt"` 只出现 F05 / laya-421m / qwen3.5-4b-base / kev-4b-adapter；
- [ ] 记录执行前 `df -B1 /` 字节数；
- [ ] 记录执行前 `find runs models -name "*.safetensors" -o -name "*.pt" | wc -l`。

## 1. 逐文件一致性复核（41 行）

对每一行 `delete_weights_only.csv` 执行：

```bash
stat -c '%i %s %Y %h' "$F"      # 必须等于 inode / logical_bytes / mtime_epoch / nlink
sha256sum "$F"                   # 必须等于 sha256 列
lsof -- "$F" 2>/dev/null         # 必须为空
readlink -f "$F"                 # 必须等于自身（不是符号链接）
```

- [ ] `inode` 41/41 一致；
- [ ] `logical_bytes` 41/41 一致；
- [ ] `mtime` 41/41 一致；
- [ ] `sha256` 41/41 一致；
- [ ] `nlink` 全为 1；
- [ ] 无进程打开；
- [ ] 无符号链接。

任一项不一致 → 该文件移出本批次，重新取证。

## 2. 依赖复核

- [ ] `grep -rn "checkpoint_latest" experiments/ our-project/code/src` 仍为 0 命中；
- [ ] `F05/checkpoints/best`、`F11/checkpoints/best`、`F15/checkpoints/best` 仍指向保留实体；
- [ ] `models/kev-4b-adapter/adapter_config.json` 的基座指向已确认（HF id 或本地路径）；
- [ ] `runs/V9-K3-GLM-LAYA-20261111/model.safetensors` 与 `checkpoint_latest/model.safetensors` sha256 仍相同。

## 3. 分批执行

建议 4 批，每批结束立即记录：

| 批次 | 内容 | 文件数 | 预计释放 |
|---|---|---:|---:|
| B1 | 重复导出（1 个） | 1 | 0.785 GiB |
| B2 | V8 候选 + head-only（18 个） | 18 | 1.16 GiB |
| B3 | Laya F12–F14（8 个，含优化器） | 8 | 6.28 GiB |
| B4 | V9 中间步骤 + P0 + R1/R2 + 11-07（14 个） | 14 | 7.53 GiB |

每批后：

- [ ] `df -B1 /` 差值 ≈ 该批 `allocated_bytes` 之和（±4 KiB/文件）；
- [ ] 抽检 2 个保留实体仍可 `safetensors` 打开；
- [ ] 记录异常（若有）。

## 4. 归档完整性

- [ ] 31 个被删实体在 `research_archive/` 均有 JSON；
- [ ] 每个 JSON 的 `files[]` 覆盖该目录全部文件；
- [ ] `research_archive_index.csv` 的 sha256 与实际文件一致；
- [ ] 服务器持久归档目录存在且校验通过（见 `20_非Checkpoint资产清理执行方案/` 中的归档说明）。

## 5. 回滚

- 权重删除不可回滚。可回滚的只有：
  - 保留实体（未动）；
  - 31 个目录中的 JSON/日志/Tokenizer（未动）；
  - 归档 JSON（含每个文件的 sha256 与原路径）。

若需恢复被删权重，只能重训：Laya 单 epoch 约 1.5–2 h（A6000），Kev 单候选 0.5–2.3 h。此成本已在 `loss_statement.md` 声明。

## 6. 禁止事项

- 不使用 `rm -rf`、不通配符、不递归目录；
- 不动 `ai-serving/models`（任何文件）；
- 不动 JSON / JSONL / Markdown / Tokenizer / 日志 / 配置；
- 不动符号链接；
- 不在自动裁剪补丁部署前启动训练。
