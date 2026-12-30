#!/usr/bin/env python3
"""Şerit kamerasından (USB web cam) video kaydeder ve gerçek FPS'i yazar.

Örnek:
  python3 kayit.py --kamera /dev/video0 --sure 20 --cikti viraj_01.avi
AI Camera için kullanılmaz; ona Picamera2 veya rpicam-vid ile erişin.
"""
import argparse
import sys
import time

import cv2


def main():
    p = argparse.ArgumentParser(description="Web cam kaydı")
    p.add_argument("--kamera", default="/dev/video0", help="aygıt yolu, numara veya video")
    p.add_argument("--sure", type=float, default=20)
    p.add_argument("--gen", type=int, default=640)
    p.add_argument("--yuk", type=int, default=480)
    p.add_argument("--fps", type=float, default=30)
    p.add_argument("--cikti", default="kayit.avi")
    a = p.parse_args()

    kam = cv2.VideoCapture(int(a.kamera) if a.kamera.isdigit() else a.kamera)
    if not kam.isOpened():
        sys.exit(f"Kamera açılamadı: {a.kamera}. 'v4l2-ctl --list-devices' ile kontrol edin.")
    kam.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    kam.set(cv2.CAP_PROP_FRAME_WIDTH, a.gen)
    kam.set(cv2.CAP_PROP_FRAME_HEIGHT, a.yuk)
    kam.set(cv2.CAP_PROP_FPS, a.fps)

    yazici, sayi, bas = None, 0, time.monotonic()
    try:
        while time.monotonic() - bas < a.sure:
            ok, kare = kam.read()
            if not ok:
                print("Kare gelmedi, kayıt bitiriliyor.")
                break
            if yazici is None:
                h, w = kare.shape[:2]
                yazici = cv2.VideoWriter(a.cikti, cv2.VideoWriter_fourcc(*"MJPG"), a.fps, (w, h))
                if not yazici.isOpened():
                    sys.exit(f"Dosya yazılamıyor: {a.cikti}")
            yazici.write(kare)
            sayi += 1
    except KeyboardInterrupt:
        pass
    finally:
        kam.release()
        if yazici is not None:
            yazici.release()
    if not sayi:
        sys.exit("Hiç kare alınamadı.")
    gecen = time.monotonic() - bas
    print(f"{a.cikti}: {sayi} kare, {w}x{h}, gerçek hız {sayi / gecen:.1f} FPS")


if __name__ == "__main__":
    main()
