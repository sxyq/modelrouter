# 发布脱敏报告

## 1. 脱敏对象

本轮新增目录下全部 `.md` / `.json` / `.csv`（共 30 个文件），逐一做字符串替换。

| 原始内容 | 替换为 | 出现位置 |
|---|---|---|
| `/home/syy/路由` | `<PROJECT_ROOT>` | disk_summary、serving_dependencies、research_dependency_report、README |
| `/home/syy/ai-serving` | `<SERVING_ROOT>` | 无实际命中（预防性规则） |
| `/home/syy` | `<HOME>` | 少量正文 |
| `10.16.15.202` | `<A6000_HOST>` | 证据文件、审计范围 |
| `k3s-infra-01` | `<A6000_HOSTNAME>` | 审计范围 |
| `/Users/sunyiyang` | `<LOCAL_HOME>` | Git 差异文档 |
| `id_ed25519_remote_server` | `<SSH_KEY>` | 审计范围 |
| 其余用户家目录名 | `<OTHER_USER_1..7>` | 审计范围 |

人工复核后又修正两处：SSH 连接行改为“运维专用 SSH 公钥（细节不公开）”；其他用户 home 改为占位符。

## 2. 扫描结果

脱敏后执行：

```
grep -rnE "/home/[a-z]|10\.16\.[0-9]+\.[0-9]+|192\.168\.|ssh -i|BEGIN OPENSSH|ghp_|sk-[A-Za-z0-9]{10}|syy" .
```

**0 命中**（除本报告自身描述的规则文本外）。

## 3. 未上传的内容

| 类别 | 处理 |
|---|---|
| 实体权重 / `optim_state.pt` / `model.safetensors` | 全部留在 A6000，未复制、未上传 |
| SSH 私钥、token、密码 | 从未读取、未写入 |
| 逐文件清单 431,144 行（95 MB） | 留在 A6000 `/tmp/audit/all_files.csv`，仓库仅保留目录级汇总 |
| 原始 `run.json` / `train_report.json` | 未整体复制；仅提取参数到 CSV |
| 完整私有请求/响应 | 未涉及 |
| 其他用户 home | 无权限，未纳入 |

## 4. 仍可被公开推断的信息

- 模型家族名（Laya / Kev）、版本号、参数量、训练超参、指标：属于研究材料，按任务要求保留。
- 机器型号（RTX A6000）、项目根目录结构：已用占位符，仅保留变量名。
- 文件哈希：可公开，用于外部复核。

## 5. 体积检查

| 项 | 值 |
|---|---:|
| 新增目录总大小 | 约 220 KB |
| 最大单文件 | `checkpoint_inventory.csv`（43 行 × 41 列）约 26 KB |
| 二进制文件 | 0 |
| 单文件 > 1 MB | 0 |

## 6. 结论

发布内容全部为文本型研究元数据，无权重、无凭据、无内网地址、无绝对私有路径。本地未脱敏原件保留在审计工作区（不随仓库发布），映射关系仅存于本地。
