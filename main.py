"""Script untuk menyalin file PREDICTED.json dari /bot ke /output."""

import shutil
from pathlib import Path

def main():
    src = Path("/bot/PREDICTED.json")
    dst = Path("/output/PREDICTED.json")
    
    if src.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
        print("Berhasil menyalin PREDICTED.json")
        if dst.exists():
            print(f"Ukuran file tujuan: {dst.stat().st_size} byte")
    else:
        print(f"File sumber tidak ditemukan: {src}")

if __name__ == "__main__":
    main()
