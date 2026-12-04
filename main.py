#!/usr/bin/env python3
"""Cerita pendek untuk animasi: Nara, ikan langit, dan lentera.

Satu cerita utuh (di bawah 1000 karakter) ditulis ke entry.txt di
direktori output make.fun.
"""

import os
from pathlib import Path

CERITA = (
    "Setiap malam, Nara (9) menaruh segelas air di jendela untuk "
    "'ikan langit' yang diceritakan ayahnya sebelum berlayar dan tak "
    "kembali. Suatu malam badai, seekor ikan mas kecil benar-benar "
    "jatuh dari awan ke gelas itu, siripnya bercahaya seperti bintang. "
    "Ikan itu hanya bisa pulang bila ada yang melepaskannya dari "
    "tempat tertinggi sambil mengucapkan selamat tinggal tanpa "
    "menangis. Nara memanjat mercusuar tua, memeluk gelas, lalu "
    "berbisik, 'Ayah, aku sudah berani.' Ia menuang air ke angin; "
    "ikan berubah jadi ratusan cahaya yang membentuk perahu ayahnya "
    "di langit, berlayar menjauh. Sejak itu Nara tak lagi menaruh "
    "gelas di jendela—ia menaruh lentera, bukan untuk menunggu yang "
    "hilang, tapi menerangi yang pulang."
)


def main() -> None:
    assert len(CERITA) <= 1000, f"cerita {len(CERITA)} karakter, batas 1000"
    tujuan = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    tujuan.mkdir(parents=True, exist_ok=True)
    (tujuan / "entry.txt").write_text(CERITA + "\n", encoding="utf-8")
    print(CERITA)


if __name__ == "__main__":
    main()
