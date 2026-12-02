# 18 完整核验与交接

## 1. 文件

| 文件 | 内容 |
|---|---|
| `evidence_index.csv` | 17 条证据来源（原始文件 + 扫描输出），含 sha256 |
| `source_file_manifest.csv` | 本次交付全部文件的路径、字节数、sha256（178 行，不含本清单自身） |
| `missing_evidence.csv` | 20 项无法核实的证据与下一步 |
| `audit_corrections.md` | 对上一轮 3 处参数错误的纠正 |
| `privacy_review.md` | 隐私与发布审查 |
| `consistency_validation.md` | 数字交叉核对 |
| `final_handover.md` | 交接摘要 |
| `security_patch/` | 自动裁剪安全补丁 + 隔离测试 + 测试输出 |

## 2. 自校验

- 全部 `.csv` 可被 `csv.reader` 解析，全部 `.json` 可被 `json.load` 解析：**0 错误**。
- 目录总大小 756 KB（不含本清单），无二进制、无 >1 MB 文件。
- `source_file_manifest.csv` 可对任意文件做 `sha256sum -c` 校验（需先转成 `sha256  path` 格式）。

## 3. 复核入口建议

1. 先读 `00_审查入口/README.md`（总览 + 第二轮索引）
2. 再读 `11_用户空间总览/README.md` 与 `storage_accounting.md`（数字口径）
3. 方案看 `17_全用户空间清理预案/README.md`
4. 安全看 `security_patch/README.md`
5. 纠错看 `audit_corrections.md`

## 4. 未决事项

- `missing_evidence.csv` 20 项（其中 6 项 HIGH）；
- `17_.../hold_for_review.csv` 4 项 HOLD（约 63 GiB）；
- 安全补丁未部署，需在项目 venv 里做集成测试。
