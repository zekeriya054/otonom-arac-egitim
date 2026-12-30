# 1. hafta: Ortak temel ve parça kontrolü

**8-14 Şubat 2027**

**Hafta sonu hedefi:** Herkes web cam'den video kaydedip Git'e kod gönderebiliyor.

Bu hafta herkes aynı araçları kullanabilir hâle gelir ve eldeki parçaların çalıştığı doğrulanır.

## Birlikte
- [ ] Yarışma kılavuzunu birlikte okuyun, görev paylaşımını kesinleştirin.
- [ ] Depoyu klonlayın; herkes kendi dalından bir değişiklik göndersin.

## Mekanik ve elektronik
- [ ] Eldeki motor, batarya, sürücü ve kabloları tek tek deneyin; bozukları listeleyin.
- [ ] Güç bütçesi çıkarın: Pi, iki kamera, STM32, motorlar.
- [ ] İki kamera ve kablolarla aracın 20×30×25 cm sınırında kalacağını ölçerek çizin.

## Görüntü işleme
- [ ] AI Camera'yı deneyin: `rpicam-hello -t 5000`
- [ ] Web cam'i bulun: `v4l2-ctl --list-devices`
- [ ] Kayıt alın: `python3 araclar/kayit.py --kamera /dev/video0 --sure 20`
- [ ] Bir karede beyaz çizgiyi eşikleyerek ayırın.

## Kontrol ve entegrasyon
- [ ] [Mevcut kod notlarını](../MEVCUT_KOD.md) okuyun ve her maddeyi kodda bulun.
- [ ] `ileri()`, `dur()`, `don()` fonksiyonlarının ne alıp ne döndüreceğini yazın.

## Takılırsanız
- **`/dev/video0` web cam değil:** AI Camera da video aygıtları oluşturur. Listeden web cam adının altındaki ilk aygıtı kullanın.
- **Aygıt numarası değişiyor:** `/dev/v4l/by-id/` altındaki sabit yolu kullanın.

## Hafta sonu
- [ ] Hedefe ulaşıldı mı? Denemeler `denemeler.csv` dosyasına yazıldı.
- [ ] Çalışan kod Git'e gönderildi.
- [ ] Ulaşılmadıysa nedeni ve gelecek haftaya kalan iş yazıldı.

[Ana sayfa](../README.md) · [Hafta 2 →](hafta-02.md)
