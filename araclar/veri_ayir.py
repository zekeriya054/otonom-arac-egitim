#!/usr/bin/env python3
"""Etiketli görüntüleri video bazında train/val/test olarak ayırır (kopyalar).

Dosya adı VIDEO__KARE.jpg biçiminde olmalı: 0303_salon_01__0042.jpg
Aynı videonun kareleri hep aynı gruba gider.
Örnek:
  python3 veri_ayir.py --goruntu ham/images --etiket ham/labels --cikti pist
"""
import argparse
import random
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ORAN = {"train": 0.7, "val": 0.2, "test": 0.1}


def ayir(videolar, tohum=42):
    """videolar: {ad: kare sayısı} -> {ad: grup}. Oranı en çok eksik gruba verir."""
    if len(videolar) < 3:
        raise ValueError("En az 3 farklı video gerekli.")
    toplam, dolu, sonuc = sum(videolar.values()), dict.fromkeys(ORAN, 0), {}
    sira = sorted(videolar)
    random.Random(tohum).shuffle(sira)
    sira.sort(key=lambda v: -videolar[v])
    for i, v in enumerate(sira):
        bos = [g for g in ORAN if g not in sonuc.values()]
        aday = bos if len(sira) - i <= len(bos) else list(ORAN)
        g = max(aday, key=lambda g: ORAN[g] * toplam - dolu[g])
        sonuc[v] = g
        dolu[g] += videolar[v]
    return sonuc


def main():
    p = argparse.ArgumentParser(description="Veri setini ayır")
    p.add_argument("--goruntu", type=Path, required=True)
    p.add_argument("--etiket", type=Path, required=True)
    p.add_argument("--cikti", type=Path, required=True)
    a = p.parse_args()
    if a.cikti.exists():
        sys.exit(f"{a.cikti} zaten var. Eski veriyle karışmaması için yeni bir ad verin.")

    gruplar = defaultdict(list)
    for f in sorted(a.goruntu.iterdir()):
        if f.suffix.lower() in {".jpg", ".jpeg", ".png"}:
            if "__" not in f.stem:
                sys.exit(f"Ad biçimi yanlış: {f.name} (beklenen: VIDEO__KARE.jpg)")
            gruplar[f.stem.split("__")[0]].append(f)
    try:
        plan = ayir({v: len(k) for v, k in gruplar.items()})
    except ValueError as e:
        sys.exit(str(e))

    for g in ORAN:
        (a.cikti / "images" / g).mkdir(parents=True)
        (a.cikti / "labels" / g).mkdir(parents=True)
    sayac, etiketsiz = dict.fromkeys(ORAN, 0), 0
    for v, kareler in gruplar.items():
        g = plan[v]
        for f in kareler:
            shutil.copy2(f, a.cikti / "images" / g / f.name)
            et = a.etiket / f"{f.stem}.txt"
            if et.exists():
                shutil.copy2(et, a.cikti / "labels" / g / et.name)
            else:
                etiketsiz += 1
            sayac[g] += 1
    n = sum(sayac.values())
    for g, s in sayac.items():
        print(f"{g:5} {s:5} görüntü (%{100 * s / n:.0f})")
    print(f"Etiketsiz: {etiketsiz}. Nesnesiz pist görüntüsü değilse etiketlemeyi unutmuşsunuzdur.")


if __name__ == "__main__":
    main()
