#!/usr/bin/env python3
"""YOLO etiketlerinde hata arar ve sınıf başına görüntü sayısını yazar.

Örnek:  python3 etiket_kontrol.py ham/labels
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

SINIFLAR = ["yaya_gecidi", "hemzemin_gecit", "tumsek", "sollama_serbest",
            "cikmaz_yol", "park", "turuncu_arac", "sari_arac"]


def satir_hatasi(satir):
    p = satir.split()
    if len(p) != 5:
        return "5 değer olmalı"
    try:
        s, (x, y, w, h) = int(p[0]), map(float, p[1:])
    except ValueError:
        return "sayı değil"
    if not 0 <= s < len(SINIFLAR):
        return f"bilinmeyen sınıf {s}"
    if not (w > 0 and h > 0 and min(x - w / 2, y - h / 2) >= -0.001
            and max(x + w / 2, y + h / 2) <= 1.001):
        return "kutu görüntü dışında veya boş"
    return None


def main():
    p = argparse.ArgumentParser(description="Etiket kontrolü")
    p.add_argument("klasor", type=Path)
    p.add_argument("--hedef", type=int, default=200)
    a = p.parse_args()
    dosyalar = [f for f in sorted(a.klasor.rglob("*.txt")) if f.name != "classes.txt"]
    if not dosyalar:
        sys.exit("Etiket dosyası bulunamadı.")
    sayac, hata = Counter(), 0
    for f in dosyalar:
        gorulen = set()
        for i, satir in enumerate(f.read_text().splitlines(), 1):
            if not satir.strip():
                continue
            h = satir_hatasi(satir)
            if h:
                print(f"HATA {f}:{i}: {h}")
                hata += 1
            else:
                gorulen.add(int(satir.split()[0]))
        sayac.update(gorulen)
    for i, ad in enumerate(SINIFLAR):
        eksik = max(0, a.hedef - sayac[i])
        print(f"{i} {ad:16} {sayac[i]:5}  {'tamam' if not eksik else f'{eksik} eksik'}")
    print(f"{len(dosyalar)} dosya, {hata} hata")
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
