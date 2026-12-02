# 交接说明（final_handover）

## 1. 本轮做了什么

对 A6000 上 ModelRouter 的全部训练资产做了只读盘点：43 个权重实体、129 个 Run、254 条 epoch 记录、234 条历史缺失节点；逐文件 SHA-256；核对 Serving / RQ / 续训依赖；静态审查保留与裁剪机制；给出 A/B/C 三档预案。**没有删除任何东西。**

## 2. 交给审查 Agent 的三件事

1. 用 `02_模型检查点/checkpoint_inventory.csv` 复核 43 个实体，重点看 `proposed_disposition=KEEP` 的 29 个是否真的都需要留。
2. 用 `05_清理策略审查/plan_A_conservative.csv` 核对 13 个拟删项，特别是 `F14-TEMP-RECOVERY` 与 `F12/F13/F14` 六个 epoch 是否还有论文引用。
3. 用 `04_评估与科研依赖/research_dependency_report.md` 验证“删了不影响 RQ1 复跑”的假设，尤其是 11-08 批（seed42）。

## 3. 必须先修的四个问题

| 优先级 | 问题 | 位置 |
|---|---|---|
| P0 | 预检在低磁盘时真实删除（`dry_run=False`） | `checkpoint_disk.py` L462–L470 |
| P0 | Serving 权重无保护 | `checkpoint_disk.py` `is_mandatory_checkpoint()` |
| P1 | pruner 默认参数是旧实验阶段（F02 / R1,R2） | `checkpoint_inventory_and_pruner.py` L370–L371 |
| P1 | `F05-e01` 的 `PRUNED_LOW_SCORE` 标签错误 | `runs/.../F05/run.json` |

## 4. 数字备忘

- 权重总量 38.57 GiB；A 档释放 12.02 GiB，B 档 13.84 GiB，C 档 27.28 GiB。
- 磁盘 87% 已用，可用 447.6 GiB，低于策略 20% 停止线。
- 真正的空间大头：Docker 镜像 134.7 GB（119.5 GB 可回收）、benchmark 产物 45 GiB。
- 不可替代：`STEP_001-e01`（已丢失）、所有 `optim_state.pt` 恢复点、正式 RQ 代表。

## 5. 明确不做的事

- 不进入正式清理。
- 不改保留策略代码。
- 不删 Docker 镜像、不清 benchmark、不做 Git GC。
- 不重启、不停止 Serving。
- 不上传任何权重、凭据、内网地址（发布版已脱敏）。

## 6. 建议的下一步顺序

1. 修 P0 两项 → 2. 用 A 档做一次 dry-run 演练（改脚本为只输出清单）→ 3. 人工确认 13 项 → 4. 执行 A 档 → 5. 观察一周 → 6. 再评估 B 档。

C 档不建议在论文定稿前使用。
