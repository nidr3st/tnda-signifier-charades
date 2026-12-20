#!/usr/bin/env python3
"""檢查 PR 新增的檔案有沒有放對地方（放檔規則見 00_docs/FILING-RULES.md）。
用法：python3 04_tools/check_layout.py <base_ref>
錯誤（exit 1）：新增頂層檔／資料夾不在白名單、往 05_prototypes-archive 放新檔、00_docs 下新增未知子資料夾、單檔超過 50 MB。
警告（只提醒，不擋）：新增圖／音／影片但 ASSETS.md 沒更新；新增 md 但沒更新任何 README／索引；單檔超過 20 MB。"""
import os, subprocess, sys
TOP_FILES = {"README.md", "AGENTS.md", "VERSIONS.md", "ASSETS.md", ".gitignore", ".gitattributes"}
TOP_DIRS = {".github", "00_docs", "01_proto-web", "03_collage-render", "04_tools", "05_prototypes-archive"}
DOCS_DIRS = {"proposal", "research", "flowcharts", "art-direction", "data-sources", "overview-images"}
MEDIA = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".mp3", ".wav", ".ogg", ".mp4", ".mov", ".webm", ".woff", ".woff2", ".ttf", ".otf", ".wasm", ".task")
base = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
out = subprocess.run(["git", "-c", "core.quotepath=off", "diff", "--name-status", "--no-renames", f"{base}...HEAD"], capture_output=True, text=True, check=True).stdout.splitlines()
changed = {l.split("\t", 1)[1] for l in out}
added = sorted(l.split("\t", 1)[1] for l in out if l.startswith("A"))
errors, warns = [], []
for p in added:
    parts = p.split("/")
    if len(parts) == 1:
        if p not in TOP_FILES: errors.append(f"頂層不能新增檔案：{p}（放進對應資料夾）")
    elif parts[0] not in TOP_DIRS:
        errors.append(f"新增了未登記的頂層資料夾：{parts[0]}/（請先和擁有者討論，並更新 00_docs/FILING-RULES.md）")
    elif parts[0] == "05_prototypes-archive":
        errors.append(f"舊版不放 repo（用 git 歷史還原）：{p}")
    elif parts[0] == "00_docs" and len(parts) > 2 and parts[1] not in DOCS_DIRS:
        errors.append(f"00_docs 下沒有這個分類：{parts[1]}/（{p}）")
    if os.path.isfile(p):
        mb = os.path.getsize(p) / 1e6
        if mb > 50: errors.append(f"檔案太大（{mb:.0f} MB > 50 MB）：{p}")
        elif mb > 20: warns.append(f"檔案偏大（{mb:.0f} MB）：{p}")
media = [p for p in added if p.lower().endswith(MEDIA)]
if media and "ASSETS.md" not in changed:
    warns.append(f"新增 {len(media)} 個圖／音／影片／模型檔，但 ASSETS.md 沒更新（例：{media[0]}）")
mds = [p for p in added if p.endswith(".md") and not p.endswith("README.md")]
if mds and not any(c.endswith("README.md") or c == "VERSIONS.md" for c in changed):
    warns.append(f"新增了 {len(mds)} 份說明檔（例：{mds[0]}），但沒更新任何 README 或 VERSIONS.md 索引")
for w in warns: print("⚠ " + w)
if errors:
    print("放檔位置有問題：")
    for e in errors: print("✗ " + e)
    sys.exit(1)
print("OK：放檔位置符合規則" + ("（有提醒，見上）" if warns else ""))
