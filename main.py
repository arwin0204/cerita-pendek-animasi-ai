#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty.

Menulis satu cerita pendek Bahasa Indonesia (<= 1000 karakter) ke
/output/entry.txt. Cerita ini deterministik: setiap run menghasilkan
teks yang sama persis.
"""

import os

# Cerita: "Layang-Layang untuk Ibu".
# Seorang ayah menerbangkan surat ke langit untuk istrinya yang sudah
# tiada; suatu sore layang-layang itu kembali membawa balasan — dan
# kebenaran di balik balasan itu adalah putrinya sendiri.
STORY = (
    "Setiap sore pukul lima, Pak Darma naik ke atap rumahnya membawa "
    "layang-layang kertas minyak. Di ekornya ia mengikat surat untuk "
    "istrinya yang sudah tiada — kabar panen mangga, harga beras, cucunya "
    "yang baru bisa berjalan. Layang-layang itu melayang di atas genting "
    "kampung, lalu ia melepaskan benangnya dan membiarkan angin membawanya "
    "pergi.\n\n"
    "Suatu sore, layang-layang itu kembali. Mendarat di pangkuannya, "
    "ekornya terikat surat baru — tulisan tangan istrinya, yang ia hafal. "
    "\"Mangganya manis tahun ini. Jangan lupa makan.\"\n\n"
    "Tangan Pak Darma gemetar. Ia menatap ke bawah — putrinya, Rani, "
    "berdiri di halaman sambil menyembunyikan pena di balik punggung.\n\n"
    "\"Ayah tahu?\" bisik Rani.\n\n"
    "Pak Darma mengangguk, melipat surat itu ke dalam saku bajunya, "
    "dekat jantung. \"Ayah tahu sejak surat pertama. Tapi langit adalah "
    "satu-satunya tempat ibumu masih menjawab.\"\n\n"
    "Sore itu mereka menerbangkan dua layang-layang bersama — naik "
    "berdampingan ke langit jingga, satu surat ayah, satu jawaban anaknya."
)

MAX_CHARS = 1000


def main() -> None:
    story = STORY.strip()
    if not story:
        raise ValueError("cerita kosong")
    if len(story) > MAX_CHARS:
        raise ValueError(
            f"cerita {len(story)} karakter, melebihi batas {MAX_CHARS}"
        )

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Tulis file saja; jangan pernah menghapus direktori /output itu sendiri.
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(story)
    print(f"menulis {len(story)} karakter ke {path}")


if __name__ == "__main__":
    main()
