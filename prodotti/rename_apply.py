#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path.cwd()
IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}

def get_sku_from_folder(category, folder_name):
    # Se è SPOSA, la SKU è il nome cartella (già pulito nel tree)
    if category == "SPOSA":
        # Nel tree SPOSA le cartelle sono LM-S-0004 etc
        return folder_name.split()[0].strip() 

    # Per le altre, la SKU è la parte prima del " - "
    # Es: "ACCE0011 - Pochette..." -> "ACCE0011"
    # Es: "F001-21 - GOLFINO..." -> "F001-21"
    return folder_name.split(" - ")[0].strip()

for category_dir in sorted([p for p in ROOT.iterdir() if p.is_dir()]):
    category = category_dir.name
    
    for product_dir in sorted([p for p in category_dir.iterdir() if p.is_dir()]):
        sku = get_sku_from_folder(category, product_dir.name)
        if not sku:
            continue

        files = sorted(product_dir.iterdir())
        txts = [f for f in files if f.suffix.lower() == ".txt"]
        imgs = sorted([f for f in files if f.suffix.lower() in IMG_EXTS])

        # Rinomina TXT
        if txts:
            src = txts[0]
            dst = product_dir / f"{sku}.txt"
            if src != dst:
                src.rename(dst)
                print(f"TXT: {sku}.txt")

        # Rinomina Immagini (ordina per mantenere la sequenza -1, -2 etc)
        for i, img in enumerate(imgs):
            ext = img.suffix.lower()
            new_name = f"{sku}{ext}" if i == 0 else f"{sku}-{i}{ext}"
            dst = product_dir / new_name
            if img != dst:
                img.rename(dst)
                print(f"IMG: {new_name}")
