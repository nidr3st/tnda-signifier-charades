#!/usr/bin/env python3
"""檢查造型庫素材：檔名齊全、PNG 透明度、尺寸（只用標準庫）。
用法：python3 04_tools/check_art_assets.py   （在 repo 根目錄）
"""
import os, struct, sys, zlib

ROOT = "01_proto-web/assets/avatar-kit"
SLOTS = {"head": 5, "hat": 4, "torso": 5, "upperarm": 4, "forearm": 4, "hand": 4, "thigh": 4, "shin": 4, "foot": 4}
expect = {}  # path -> (w, h) 或 None
for side in ("khh", "ams"):
    for slot, n in SLOTS.items():
        for i in range(1, n + 1):
            expect[f"parts/{side}/{slot}_{i}.png"] = None  # 部件尺寸依錨點，不檢查
    for part in ("far", "mid", "near"):
        expect[f"scenes/{side}_morning_{part}.png"] = (1920, 1080)
for i in range(1, 7):
    expect[f"parts/shared/prop_{i}.png"] = None
for s in ("umbrella", "wind", "crowd", "dragon", "tulip", "coffee"):
    expect[f"stickers/{s}.png"] = (256, 256)


def ihdr(path):
    with open(path, "rb") as f:
        b = f.read(26)
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h, depth, ctype = struct.unpack(">IIBB", b[16:26])
    return w, h, ctype


def main():
    errs, warns, count = [], [], 0
    for rel, size in expect.items():
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            errs.append(f"缺檔或檔名不對：{rel}")
            continue
        info = ihdr(p)
        if not info:
            errs.append(f"不是有效的 PNG：{rel}")
            continue
        count += 1
        w, h, ctype = info
        if not rel.endswith("_far.png") and ctype not in (4, 6, 3):
            errs.append(f"不是透明底（需要 alpha）：{rel}")
        if size and (w, h) not in (size, (size[0] * 2, size[1] * 2)):
            warns.append(f"尺寸 {w}×{h} 與約定 {size[0]}×{size[1]}（或 2 倍）不同：{rel}")
    for extra in ("anchors.json", "icons/manifest.json"):
        if os.path.exists(os.path.join(ROOT, extra)):
            count += 1
        else:
            errs.append(f"缺檔：{extra}")
    ev = os.path.join(ROOT, "icons/events")
    if os.path.isdir(ev):
        for f in sorted(os.listdir(ev)):
            if f.endswith(".png"):
                count += 1
                info = ihdr(os.path.join(ev, f))
                if info and info[2] not in (4, 6, 3):
                    errs.append(f"不是透明底：icons/events/{f}")
                if info and (info[0], info[1]) not in ((512, 512), (1024, 1024)):
                    warns.append(f"尺寸 {info[0]}×{info[1]}（約定 512×512）：icons/events/{f}")
    for w in warns:
        print("⚠", w)
    if errs:
        for e in errs:
            print("✗", e)
        return 1
    print(f"OK：{count} 個素材檔名與透明度符合約定")
    return 0


sys.exit(main())
