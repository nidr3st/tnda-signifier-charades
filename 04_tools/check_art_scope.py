#!/usr/bin/env python3
"""美術分支範圍檢查：分支名以 art/ 開頭時，只允許改美術範圍內的檔案。
用法：python3 04_tools/check_art_scope.py <base，例如 origin/main> [--force]
CI 會用環境變數 GITHUB_HEAD_REF 判斷分支；本機加 --force 直接檢查。
範圍說明見 00_docs/HANDOFF-ART.md。
"""
import os, subprocess, sys

ALLOWED_PREFIX = (
    "01_proto-web/assets/",
    "01_proto-web/images/",
    "03_collage-render/",
    "00_docs/art-direction/",
)
ALLOWED_FILES = {
    "01_proto-web/css/ui.css",
    "01_proto-web/render/skin_collage.js",
    "01_proto-web/render/collage_kit.js",
    "01_proto-web/render/scene.js",
    "01_proto-web/render/doll.js",
    "ASSETS.md",
}
MEDIA = (".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif", ".mp3", ".wav", ".ogg", ".mp4", ".woff", ".woff2", ".ttf", ".otf")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    base = args[0] if args else "origin/main"
    head = os.environ.get("GITHUB_HEAD_REF", "")
    if not force and not head.startswith("art/"):
        print("非 art/ 分支，略過美術範圍檢查。")
        return 0
    out = subprocess.run(
        ["git", "-c", "core.quotepath=off", "diff", "--name-status", "--no-renames", f"{base}...HEAD"],
        capture_output=True, text=True)
    if out.returncode != 0:
        print(out.stderr)
        return 2
    bad, media, assets_md = [], [], False
    for line in out.stdout.splitlines():
        st, _, path = line.partition("\t")
        if path == "ASSETS.md":
            assets_md = True
        if path in ALLOWED_FILES or path.startswith(ALLOWED_PREFIX):
            if st == "A" and path.lower().endswith(MEDIA):
                media.append(path)
            continue
        bad.append(path)
    if bad:
        print("✗ 這次美術 PR 包含美術範圍以外的檔案：")
        for p in bad:
            print("   ", p)
        print("這些檔案不在這次美術接手的範圍內；若需要調整，請在 PR 留言說明，由維護者一起討論。（範圍見 00_docs/HANDOFF-ART.md）")
        return 1
    if media and not assets_md:
        print("⚠ 新增了素材但 ASSETS.md 沒有更新（來源、作者、授權）：")
        for p in media[:10]:
            print("   ", p)
    print("OK：只動了美術範圍內的檔案")
    return 0


sys.exit(main())
