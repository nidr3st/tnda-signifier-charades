#!/usr/bin/env python3
"""檢查 PR 有沒有動到唯讀（受保護）檔案。用法：python3 04_tools/check_protected.py <base_ref>
受保護路徑見 PROTECTED。允許「新增」檔案，但不允許修改、刪除或改名。
有 PR 標籤或變數 ALLOW_PROTECTED=1（擁有者自己審核過）時略過。"""
import os, subprocess, sys
PROTECTED = [
    "00_docs/proposal/spec-v6/", "00_docs/proposal/handoff-v3.md",
    "00_docs/proposal/concept-v1/", "00_docs/proposal/meaning-v1/",
    "00_docs/proposal/archive/", "05_prototypes-archive/",
    "AGENTS.md", ".github/",
]
base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
out = subprocess.run(["git", "diff", "--name-status", "--no-renames", f"{base}...HEAD"],
                     capture_output=True, text=True, check=True).stdout.splitlines()
bad = []
for line in out:
    status, path = line.split("\t", 1)
    if status != "A" and any(path == p or path.startswith(p) for p in PROTECTED):
        bad.append(f"{status}\t{path}")
if bad and os.environ.get("ALLOW_PROTECTED") != "1":
    print("這個 PR 動到受保護檔案（只能新增，不能改或刪）：")
    print("\n".join(bad))
    print("若真的需要改，請在 PR 說明原因，由 @nidr3st 審核；規格相關請先問 @nidr3st。")
    sys.exit(1)
print("OK：沒有動到受保護檔案")
