import os, shutil
from datetime import datetime

DOWNLOADS = os.path.expanduser("~/Downloads")  # safer than hardcoding
DEST = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Pictures": [".jpg", ".jpeg", ".png"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".tar", ".gz"],
}

if not os.path.exists(DOWNLOADS):
    raise FileNotFoundError(f"Downloads folder not found: {DOWNLOADS}")

for fname in os.listdir(DOWNLOADS):
    src = os.path.join(DOWNLOADS, fname)
    if os.path.isdir(src):
        continue
    ext = os.path.splitext(fname)[1].lower()
    for folder, exts in DEST.items():
        if ext in exts:
            target_dir = os.path.join(DOWNLOADS, folder)
            os.makedirs(target_dir, exist_ok=True)
            base, _ = os.path.splitext(fname)
            new_name = f"{base}_{datetime.now().strftime('%Y%m%d')}{ext}"
            shutil.move(src, os.path.join(target_dir, new_name))
            print(f"Moved {fname} → {folder}/")

