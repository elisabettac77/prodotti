#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path.cwd()
IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}

def extract_sku(category, folder_name):
    if category == "SPOSA":
        return folder_name.strip()

    name = folder_name.strip()

    m = re.match(r'^([A-Za-z0-9]+(?:\s*-\s*[A-Za-z0-9]+)?)', name)
    if not m:
        return ""

    sku = m.group(1)
    sku = re.sub(r'\s*-\s*', '-', sku)
    sku = re.sub(r'\s+', '', sku)
    return sku

for category_dir in sorted([p for p in ROOT.iterdir() if p.is_dir()]):
    category = category_dir.name

    for product_dir in sorted([p for p in category_dir.iterdir() if p.is_dir()]):
        sku = extract_sku(category, product_dir.name)
        if not sku:
            print(f"[SKIP SKU] {product_dir}")
            continue

        files = sorted(product_dir.iterdir())

        txts = [f for f in files if f.suffix.lower() == ".txt"]
        imgs = sorted([f for f in files if f.suffix.lower() in IMG_EXTS])

        if txts:
            src = txts[0]
            dst = product_dir / f"{sku}.txt"
            if src.name != dst.name:
                print(f"TXT  {src.name}  ->  {dst.name}")

        for i, img in enumerate(imgs):
            ext = ".jpg" if img.suffix.lower() in {".jpg", ".jpeg"} else img.suffix.lower()
            new_name = f"{sku}{ext}" if i == 0 else f"{sku}-{i}{ext}"
            if img.name != new_name:
                print(f"IMG  {img.name}  ->  {new_name}")
