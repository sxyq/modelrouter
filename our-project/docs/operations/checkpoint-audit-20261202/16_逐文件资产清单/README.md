# 16 逐文件资产清单

## 1. 为什么不是全部 113 万行

HOME 共 **1,130,015 个文件**。全量 CSV 约 200 MB，不适合放进公开仓库，也会超出 GitHub 单文件建议体积。

本目录采取"**阈值 + 分片 + 索引**"：

| 范围 | 行数 | 说明 |
|---|---:|---|
| ≥ 10 MB | **1,608** | 本目录全部 CSV，占 HOME 实际占用的 **97.3%** |
| ≥ 100 MB | 372 | `../01_存储资产/` 中已有 |
| < 10 MB | ~112.8 万 | 只提供目录级汇总（`11_用户空间总览/user_space_inventory.csv`） |

这不是"只挑大的"，而是**按占用覆盖率取舍**：1,608 个文件已经解释了 97.3% 的空间，再往下切对清理决策没有边际价值。

## 2. 文件

| 文件 | 内容 |
|---|---|
| `inventory_index.csv` | 分片索引：每片的路径前缀、行数、总字节 |
| `shards/ai_serving.csv` | `ai-serving/` 下 ≥10 MB 文件 |
| `shards/modelrouter.csv` | `路由/` 下 |
| `shards/pcg.csv` | `Project-Code-Generation*` |
| `shards/codellama.csv` | `codellama-lora/` |
| `shards/other.csv` | 其余（含 `.cache` `.Trash` 等） |

字段：`rel_path, size, allocated, mtime, inode, nlink, ext`。

## 3. 字段定义

| 字段 | 含义 |
|---|---|
| `size` | `st_size`，逻辑大小 |
| `allocated` | `st_blocks * 512`，实际磁盘占用 |
| `mtime` | 修改时间（epoch 秒） |
| `inode` | inode 号，可用于判重 |
| `nlink` | 硬链接数；本轮全部为 1，无硬链接共享 |
| `ext` | 扩展名小写 |

## 4. 已知局限

- 不含 <10 MB 文件，因此不能用于"找小文件重复"；
- 不含符号链接（扫描时跳过），符号链接清单见 `../02_模型检查点/checkpoint_inventory.csv` 的 `symlink_target`；
- `mtime` 不等于"最后访问"，没有 atime 证据，**不能用它判断是否可删**。

## 5. 复现方式

```bash
find <HOME> -xdev -type f -size +10M \
  -printf "%s\t%b\t%T@\t%i\t%n\t%p\n" > files_10mb.tsv
```

只读命令，本轮执行耗时 8 秒。
