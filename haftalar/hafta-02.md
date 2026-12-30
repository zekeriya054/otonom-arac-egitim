# 2. hafta: Motor sürme ve kamerada hazır model

**15-21 Şubat 2027**

**Hafta sonu hedefi:** Araç kodla ileri gidiyor, dönüyor, duruyor; hazır YOLO11n AI Camera'da çalışıyor.

Pi, STM32'ye seri porttan `M1:hız` ve `M2:hız` gönderir (M1 sol, M2 sağ, -100 ile 100 arası).

## Birlikte
- [ ] Pi programını çalışırken `kill -9` ile kapatın. Motorlar durmuyorsa zaman aşımı eksiktir.

## Mekanik ve elektronik
- [ ] Aracı takoza alın, tekerlekler boşta dönsün.
- [ ] Pi TX (GPIO14) → STM32 PA10, Pi RX (GPIO15) → PA9, GND → GND bağlayın.
- [ ] Pi için 5 V / 3 A beslemeyi motorlar çalışırken ölçün.

## Görüntü işleme
- [ ] Pi'de `sudo apt install imx500-all` çalıştırıp yeniden başlatın.
- [ ] Bilgisayarda hazır `yolo11n.pt` modelini `format="imx"` ile dönüştürün.
- [ ] `packerOut.zip` dosyasını Pi'ye kopyalayıp `modlib` örneğiyle çalıştırın.

## Kontrol ve entegrasyon
- [ ] `raspi-config` ile seri konsolu kapatın, seri donanımı açın.
- [ ] `/boot/firmware/config.txt` dosyasına `dtoverlay=disable-bt` ekleyip yeniden başlatın.
- [ ] Önce `motor_test.py --kuru`, sonra `motor_test.py --sol 25 --sag 25 --sure 2`
- [ ] STM32'de `M1:hız` ve `M2:hız` komutlarını okuyup motorları sürün; ileri, geri ve durmayı iki motorda da deneyin.
- [ ] STM32'ye **zaman aşımı** ekleyin: 300 ms komut gelmezse iki motor da dursun.

## Takılırsanız
- **Motor hiç dönmüyor:** Gönderilen biçimi, ortak GND'yi ve TX/RX'in çapraz bağlandığını kontrol edin.
- **Dönüştürme hata veriyor:** Python 3.10-3.12 ve Java 17+ gerekir. Debian 13'ün varsayılan Python'u 3.13'tür.

## Hafta sonu
- [ ] Hedefe ulaşıldı mı? Denemeler `denemeler.csv` dosyasına yazıldı.
- [ ] Çalışan kod Git'e gönderildi.
- [ ] Ulaşılmadıysa nedeni ve gelecek haftaya kalan iş yazıldı.

[← Hafta 1](hafta-01.md) · [Ana sayfa](../README.md) · [Hafta 3 →](hafta-03.md)
