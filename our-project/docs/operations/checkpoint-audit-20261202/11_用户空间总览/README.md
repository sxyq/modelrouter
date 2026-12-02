# 11 用户空间总览

## 1. 一句话

A6000 上 `syy` 的 HOME 实际占用 **701.71 GiB**（逻辑 756.07 GiB，1,130,015 个文件），占根分区 3.44 TiB 的 19.9%。其中 **306.6 GiB 是 ai-serving**，**350.1 GiB 是 ModelRouter**，两者合计 93.5%。

## 2. 文件系统

| 挂载点 | 设备 | 类型 | 总容量 | 已用 | 可用 | df Use% | 真实占用率 | 保留块 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `/` | `/dev/nvme0n1p2` | ext4 | 3.44 TiB | 2.82 TiB | 447.6 GiB | 87% | 82.2% | 178.8 GiB |
| `/boot/efi` | `/dev/nvme0n1p1` | vfat | 1 GiB | 6.1 MiB | 1018 MiB | 1% | 0.6% | 0 |

**df 87% 与真实 82.2% 的差**：ext4 默认给 root 保留 5%（约 178.8 GiB），`df` 的 Use% 按 `used/(used+avail)` 算，不含保留块；按 `used/total` 算只有 82.2%。这也是"可用空间看起来比实际少"的原因。

没有独立数据盘，HOME 就在 `/` 上。inode 使用率 5%，无 inode 压力。

## 3. 一级目录

| 目录 | 实际占用 GiB | 文件数 | 类别 | 说明 |
|---|---:|---:|---|---|
| `ai-serving` | 306.6 | 279,157 | 模型服务 | 模型 269.3 + env 30.5 + tmp 4.1 |
| `路由` | 350.1 | 641,318 | ModelRouter | .runtime 229.8 + our-project 46.6 + runs 39.5 + data 23.3 + models 9.6 |
| `Project-Code-Generation` | 16.5 | 77,303 | 代码生成 | 实验结果 14.6 |
| `codellama-lora` | 8.1 | 56,797 | LLM 微调 | venv 7.5 |
| `.cache` | 7.0 | 1,253 | 缓存 | HF 6.2 + pip 0.5 |
| `bridge-component-study` | 3.6 | 4,486 | 桥梁视觉 | 泾河大桥 |
| `jinghe-bridge` | 3.4 | 1,929 | 桥梁视觉 | outputs 3.3 |
| `mengoo` | 1.5 | 6,266 | 运行时 | wine |
| `Project-Code-Generation-hy4` | 1.5 | 2,492 | 代码生成 | 实验备份 |
| `.Trash` | 1.2 | 21,130 | 回收站 | 30 天前 |
| `.local` | 1.1 | 5,592 | 用户安装 | opt 1.1 |
| `go` | 0.6 | 27,156 | 工具链 | |
| 其他 | <0.3 | — | — | `opt` `snap` `data` `logs` 等 |

完整明细见 `user_space_inventory.csv`（33 个一级目录）与 `12_逐项目存储资产/`。

## 4. 与上一轮 685 GiB 的差异

2026-12-02 23:31 `du -sh <HOME>` = 685 GiB；本轮 701.71 GiB。差 16.7 GiB 的来源已定位：
`路由/.runtime/verifier-dependencies` 从 15 GiB 涨到 **31.4 GiB**（162,091 个文件），是 benchmark 运行中在持续写入的依赖缓存。**不是统计口径变化。**

## 5. 与 df 的差额

`df` 已用 2.82 TiB，`du <HOME>` 只有 0.69 TiB。差额 2.1 TiB 属于：
- 其他用户 HOME（`/home/{lc,wsy,wy,jack,lhy,lyk,ncz}`，无读权限）——约 1.6 TiB
- `/data`（root 所有，505 GiB）
- `/var/lib/docker` 系统层（k3s）、`/usr`、`/var/log`
- 未归因差额：**UNKNOWN**，不做猜测

## 6. 文件类型分布（前 5）

| 扩展名 | 逻辑 GiB |
|---|---:|
| `.safetensors` | 360.5 |
| `.qcow2` | 196.7 |
| `.jsonl` | 42.9 |
| `.json` | 8.4 |
| `.pt` | 7.1 |

`.safetensors` 一项就占 47.7%，且 88% 在 `ai-serving/models`。

## 7. 相关文件

- `filesystem_inventory.csv` — 挂载点级
- `user_space_inventory.csv` — 一级目录级
- `scan_scope.json` — 扫描范围与排除项
- `coverage_report.json` — 覆盖率与未归因差额
- `storage_accounting.md` — df/du 差异的完整推导

> 扫描时间 2026-12-03 00:03 CST，方法：单次 `os.scandir` 遍历，`lstat`，不跟随符号链接；1,130,015 文件，13 秒完成。
