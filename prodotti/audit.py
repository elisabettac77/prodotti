#!/usr/bin/env python3
import csv
import re
from pathlib import Path

ROOT = Path.cwd()

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
TEXT_EXTS = {".txt"}
DOC_EXTS = {".doc", ".docx"}

def extract_sku(category, folder_name):
    if category == "SPOSA":
        return folder_name.strip()
    m = re.match(r"^\s*([A-Za-z0-9]+(?:\s*-\s*[A-Za-z0-9]+)*)", folder_name)
    if not m:
        return ""
    raw = m.group(1).strip()
    raw = re.sub(r"\s+", " ", raw)
    if " - " in raw:
        parts = [p.strip() for p in raw.split(" - ") if p.strip()]
        if len(parts) == 2 and len(parts[0]) <= 6 and parts[1].isdigit():
            return f"{parts[0]}-{parts[1]}"
    return raw.replace(" ", "")

rows = []

for category_dir in sorted([p for p in ROOT.iterdir() if p.is_dir()]):
    category = category_dir.name
    for product_dir in sorted([p for p in category_dir.iterdir() if p.is_dir()]):
        files = list(product_dir.iterdir())
        txts = [f.name for f in files if f.suffix.lower() in TEXT_EXTS]
        docs = [f.name for f in files if f.suffix.lower() in DOC_EXTS]
        imgs = [f.name for f in files if f.suffix.lower() in IMG_EXTS]

        sku = extract_sku(category, product_dir.name)

        anomalies = []
        if not sku:
            anomalies.append("sku_non_estratta")
        if not txts and category != "SPOSA":
            anomalies.append("txt_mancante")
        if not imgs:
            anomalies.append("immagini_mancanti")
        if len(txts) > 1:
            anomalies.append("piu_txt")
        if len(docs) > 1:
            anomalies.append("piu_doc")

        rows.append({
            "categoria": category,
            "cartella": product_dir.name,
            "sku_presunta": sku,
            "txt": " | ".join(txts),
            "doc": " | ".join(docs),
            "n_immagini": len(imgs),
            "anomalie": " | ".join(anomalies)
        })

with open("audit_report.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "categoria", "cartella", "sku_presunta", "txt", "doc", "n_immagini", "anomalie"
    ])
    writer.writeheader()
    writer.writerows(rows)

print("Creato audit_report.csv")
