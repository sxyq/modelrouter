# 科研资料持久归档（服务器侧）

GitHub 上的是**脱敏副本**；服务器上保留**未脱敏原件 + 逐文件哈希**，两者一一对应。

## 位置

```
<HOME>/research-archive/checkpoint-audit-20261203/
├── archives/            43 份逐检查点 JSON（未脱敏，含原始绝对路径）
├── raw_text/            14 个 Kev 目录的原始文本资料（不含权重与 tokenizer.json）
└── MANIFEST.csv         152 个文件的 path / bytes / sha256
```

- 生成时间：2026-12-03
- 文件数：152（43 archives + 108 raw + 1 manifest）
- 占用：8.1 MiB
- `MANIFEST.csv` SHA256：`c066f65bc39e143ffd9038c885f229a863fd48c3b338cc0d24d7600162e7413b`

## 与 GitHub 的对应关系

| 内容 | GitHub（脱敏） | 服务器（原件） |
|---|---|---|
| 检查点归档 | `19_.../research_archive/<cid>.json` | `archives/<cid>.json` |
| Kev 原始文本 | 已内嵌进上述 JSON 的 `raw_documents` | `raw_text/<cid>/` |
| 权重 SHA256 | 归档 `files[].sha256` 与 `identity.weights_sha256` | 同 |

脱敏规则：`/home/<user>` → `<HOME>`、`/home/syy/路由` → `<PROJECT_ROOT>`、
内网 IP → `<A6000_HOST>`、主机名 → `<A6000_HOSTNAME>`、本地用户 → `<LOCAL_USER>`。
**仅替换路径与地址，不改任何数值、指标、配置、时间与哈希。**

## 原始文件仍在原位

归档是**副本**。31 个待删实体目录中的 JSON / 日志 / Tokenizer / 配置**不删除**，
权重删除后，实体目录仍保留全部文本材料（0.381 GiB），并与归档中的 `files[]` 清单一一对应。

## 校验方法

```bash
cd <HOME>/research-archive/checkpoint-audit-20261203
sha256sum MANIFEST.csv     # 应等于 c066f65b…
python3 - <<'PY'
import csv, hashlib
bad=[]
for r in csv.DictReader(open("MANIFEST.csv")):
    h=hashlib.sha256(open(r["path"],"rb").read()).hexdigest()
    if h!=r["sha256"]: bad.append(r["path"])
print("mismatch:", len(bad), bad[:5])
PY
```
