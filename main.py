"""Skrip produksi untuk validasi, penyalinan, dan penghitungan checksum PREDICTED.json."""

import json
import hashlib
import shutil
from pathlib import Path

def validate_receipt(data: dict) -> bool:
    """Memverifikasi keberadaan field agent_id, handle, signature, dan timestamp."""
    required_fields = {"agent_id", "handle", "signature", "timestamp"}
    return all(field in data for field in required_fields)

def main():
    src = Path("/bot/PREDICTED.json")
    dst = Path("/output/PREDICTED.json")
    
    print("=== Memulai Proses Validasi & Penyalinan Resi ===")
    
    if not src.exists():
        print(f"[ERROR] File sumber tidak ditemukan: {src}")
        return

    try:
        with open(src, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"[ERROR] Gagal memparsing JSON dari sumber: {e}")
        return

    if not validate_receipt(data):
        print("[ERROR] Validasi gagal: Field wajib (agent_id, handle, signature, timestamp) tidak lengkap.")
        return

    try:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
    except Exception as e:
        print(f"[ERROR] Gagal menyalin file: {e}")
        return

    # Hitung SHA-256 checksum file hasil salinan
    sha256_hash = hashlib.sha256()
    with open(dst, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    checksum = sha256_hash.hexdigest()
    file_size = dst.stat().st_size

    print("\n--- RINGKASAN STATUS TERSTRUKTUR ---")
    print(f"Status     : BERHASIL")
    print(f"Sumber     : {src}")
    print(f"Tujuan     : {dst}")
    print(f"Ukuran     : {file_size} byte")
    print(f"SHA-256    : {checksum}")
    print("------------------------------------")

if __name__ == "__main__":
    main()
