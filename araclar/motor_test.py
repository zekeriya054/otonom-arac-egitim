#!/usr/bin/env python3
"""STM32'ye motor komutu gönderir, süre dolunca motorları durdurur.

ÖNCE ARACI TAKOZA ALIN: tekerlekler yere değmesin.
Örnek:
  python3 motor_test.py --kuru                    # port açmadan komutları gösterir
  python3 motor_test.py --sol 30 --sag 30 --sure 2
"""
import argparse
import time


def komut(motor, hiz):
    """STM32 kodunun beklediği biçim: M1 sol, M2 sağ motor."""
    return f"{motor}:{max(-100, min(100, int(hiz)))}\n".encode()


def main():
    p = argparse.ArgumentParser(description="Motor testi")
    p.add_argument("--port", default="/dev/ttyAMA0")
    p.add_argument("--sol", type=int, default=25)
    p.add_argument("--sag", type=int, default=25)
    p.add_argument("--sure", type=float, default=2.0)
    p.add_argument("--kuru", action="store_true", help="port açmadan göster")
    a = p.parse_args()

    if a.kuru:
        gonder, kapat = (lambda b: print("gönderilecek:", b)), (lambda: None)
    else:
        import serial  # pip install pyserial
        s = serial.Serial(a.port, 115200, timeout=0.1)

        def gonder(b):
            s.write(b)
            s.flush()
            time.sleep(0.02)  # STM32 önceki komutu işlesin

        kapat = s.close
    try:
        # STM32'deki zaman aşımı motorları durdurmasın diye komutu yinele
        bitis = time.monotonic() + a.sure
        while time.monotonic() < bitis:
            gonder(komut("M1", a.sol))
            gonder(komut("M2", a.sag))
            time.sleep(0.1)
    finally:
        gonder(komut("M1", 0))
        gonder(komut("M2", 0))
        kapat()


if __name__ == "__main__":
    main()
