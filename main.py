#!/usr/bin/env python3
"""Cerita pendek untuk animasi AI: 'Layang-layang Terakhir'.

Satu cerita Bahasa Indonesia (di bawah 1000 karakter), ditulis ke
/output/entry.txt mengikuti aturan kompetisi make.fun.
"""

import os
import sys

STORY = (
    "Layang-layang Terakhir\n"
    "\n"
    "Setiap sore, Pak Darma menerbangkan layang-layang yang dijahit "
    "dari surat-surat istrinya\u2014kertas kuning bertinta biru, dirangkai "
    "menjadi sayap merah muda. Orang-orang kota menertawakannya, "
    "sampai suatu sore benang itu putus. Layang-layang melayang di "
    "atas atap-atap, dan surat-suratnya berhamburan seperti burung kertas. "
)

STORY += (
    "Anak-anak berlarian mengejarnya, membaca satu baris, lalu menangis: "
    "'Jangan lupa makan.' 'Maafkan ayahmu.' 'Aku bangga padamu.' "
    "Malam itu, seluruh kota menyalakan lampion dan menulis surat "
    "untuk orang yang mereka rindukan. Pak Darma tersenyum di bawah "
    "langit yang akhirnya penuh cahaya\u2014penuh kata-kata yang akhirnya "
    "sampai. Di kejauhan, layang-layang itu masih terlihat: titik merah "
    "muda di langit jingga, seperti hati yang akhirnya pulang."
)


def resolve_output_path():
    """Tentukan path entry.txt.

    Urutan: ENTRY_OUT (file atau direktori) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> cwd sebagai last resort (di main).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(STORY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
