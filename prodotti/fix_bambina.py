#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path.cwd()
TARGET_DIR = ROOT / "BAMBINA"
IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}

def get_bambina_sku(folder_name):
    name = folder_name.strip()

    m = re.match(r'^(F\d{3}-\d{2})\b', name, re.IGNORECASE)
    if m:
        return m.group(1).upper()

    m = re.match(r'^(F\d{3})\s*-\s*(\d{2})\b', name, re.IGNORECASE)
    if m:
        return f"{m.group(1).upper()}-{m.group(2)}"

    return ""

for product_dir in sorted([p for p in TARGET_DIR.iterdir() if p.is_dir()]):
    sku = get_bambina_sku(product_dir.name)

    if not sku:
        print(f"[SKIP] SKU non riconosciuta: {product_dir.name}")
        continue

    files = sorted(product_dir.iterdir())
    txts = [f for f in files if f.suffix.lower() == ".txt"]
    imgs = sorted([f for f in files if f.suffix.lower() in IMG_EXTS])

    if txts:
        src = txts[0]
        dst = product_dir / f"{sku}.txt"
        if src.name != dst.name:
            tmp = product_dir / f"__tmp__{src.name}"
            src.rename(tmp)
            tmp.rename(dst)
            print(f"TXT OK  {src.name} -> {dst.name}")

    for i, img in enumerate(imgs):
        ext = ".jpg" if img.suffix.lower() in {".jpg", ".jpeg"} else img.suffix.lower()
        new_name = f"{sku}{ext}" if i == 0 else f"{sku}-{i}{ext}"
        dst = product_dir / new_name

        if img.name != dst.name:
            tmp = product_dir / f"__tmp__{img.name}"
            img.rename(tmp)
            tmp.rename(dst)
            print(f"IMG OK  {img.name} -> {dst.name}")
