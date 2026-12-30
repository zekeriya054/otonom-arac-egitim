#!/usr/bin/env python3
"""Pist denemelerinin başarı oranını görev görev özetler.

CSV başlığı: tarih,gorev,sonuc,not   (sonuc: 1 başarılı, 0 başarısız)
Örnek:  python3 deneme_ozeti.py ../denemeler.csv
"""
import argparse
import csv
import sys
from collections import defaultdict


def main():
    p = argparse.ArgumentParser(description="Deneme özeti")
    p.add_argument("csv")
    p.add_argument("--hedef", type=float, default=0.8)
    a = p.parse_args()
    d = defaultdict(list)
    with open(a.csv, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            if (r.get("sonuc") or "").strip() not in {"0", "1"}:
                sys.exit(f"Satır {i}: sonuc 0 veya 1 olmalı")
            d[r["gorev"].strip()].append(int(r["sonuc"]))
    if not d:
        sys.exit("Kayıtlı deneme yok.")
    for g, s in sorted(d.items()):
        son = s[-10:]
        oran = sum(son) / len(son)
        durum = "az deneme" if len(son) < 10 else "HAZIR" if oran >= a.hedef else "çalışılmalı"
        print(f"{g:18} son {len(son):2} deneme: {sum(son):2} başarılı  %{100 * oran:3.0f}  {durum}")


if __name__ == "__main__":
    main()
