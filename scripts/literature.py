"""调用固定 v2 文献库中的唯一解析器，不复制索引或 PDF。"""
import os
from pathlib import Path
import runpy
import subprocess

repo = Path(__file__).resolve().parent.parent
if os.environ.get('LITERATURE_ROOT'):
    root = Path(os.environ['LITERATURE_ROOT']).expanduser()
else:
    common = Path(subprocess.check_output(
        ['git', '-C', str(repo), 'rev-parse', '--path-format=absolute', '--git-common-dir'], text=True).strip()).parent
    roots = [common / '论文与汇报/参考文献', repo.parent / 'Project-Code-Generation/论文与汇报/参考文献']
    root = next((p for p in roots if (p / '索引/resolve.py').is_file()), None)
    if root is None:
        raise SystemExit('未找到固定 v2 文献库；请设置 LITERATURE_ROOT')
runpy.run_path(str(root / '索引/resolve.py'), run_name='__main__')
