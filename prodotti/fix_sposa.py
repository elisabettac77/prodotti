#!/usr/bin/env python3
from pathlib import Path

ROOT = Path.cwd()
SPOSA_DIR = ROOT / "SPOSA"
IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}

for product_dir in sorted([p for p in SPOSA_DIR.iterdir() if p.is_dir()]):
    sku = product_dir.name.strip()

    files = sorted(product_dir.iterdir())
    imgs = sorted([f for f in files if f.suffix.lower() in IMG_EXTS])
    docs = [f for f in files if f.suffix.lower() == ".doc"]
    txt_path = product_dir / f"{sku}.txt"

    # 1. Rinomina immagini
    for i, img in enumerate(imgs):
        ext = ".jpg" if img.suffix.lower() in {".jpg", ".jpeg"} else img.suffix.lower()
        new_name = f"{sku}{ext}" if i == 0 else f"{sku}-{i}{ext}"
        dst = product_dir / new_name

        if img.name != dst.name:
            tmp = product_dir / f"__tmp__{img.name}"
            img.rename(tmp)
            tmp.rename(dst)
            print(f"IMG OK  {img.name} -> {dst.name}")

    # 2. Uniforma il DOC se presente
    for doc in docs:
        if doc.name.lower() == "scheda tecnica.doc":
            dst = product_dir / f"{sku}.doc"
            if doc.name != dst.name:
                tmp = product_dir / f"__tmp__{doc.name}"
                doc.rename(tmp)
                tmp.rename(dst)
                print(f"DOC OK  {doc.name} -> {dst.name}")

    # 3. Crea il TXT template se manca
    if not txt_path.exists():
        content = f"""SKU: {sku}
Titolo:
Categoria: SPOSA
Linea:
Descrizione breve:
Descrizione lunga:
Materiali:
Colori:
Taglia:
Misure:
Dettagli tecnici:
Note:
"""
        txt_path.write_text(content, encoding="utf-8")
        print(f"TXT OK  creato {txt_path.name}")
