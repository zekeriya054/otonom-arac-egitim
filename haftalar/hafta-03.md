# 3. hafta: Montaj ve iki kameranın yerleşimi

**22-28 Şubat 2027**

**Hafta sonu hedefi:** İki kamera takılıyken araç 20×30×25 cm kutuya rahat sığıyor.

Kameraların yerini bu hafta kesinleştirin. Sonradan değişirse perspektif ayarı da toplanan veri de bozulur.

## Birlikte
- [ ] Test pistinin ilk parçasını kurun: düz yol ve bir viraj, bant 5 cm.
- [ ] İki kamera açıkken 10 dakika çalıştırıp FPS ve sıcaklığı yazın: `vcgencmd measure_temp`

## Mekanik ve elektronik
- [ ] **Web cam:** ortada, yüksekte, aşağı eğik. Yakın kenarda aracın önündeki ilk 15-20 cm görünsün.
- [ ] **AI Camera:** ileriye dönük; 20-33 cm yükseklikteki tabelaları görsün.
- [ ] Her iki yuvayı vidayla sabitleyin, açıyı işaretleyin.

## Görüntü işleme
- [ ] Web cam'de iki şerit çizgisinin düzde ve virajda göründüğünü doğrulayın.
- [ ] AI Camera'da tabelanın 30, 60, 100 ve 150 cm'den göründüğünü doğrulayın.
- [ ] AI Camera'nın netliğini 60-100 cm'ye ayarlayın.
- [ ] Satranç tahtasıyla web cam'i kalibre edin.

## Kontrol ve entegrasyon
- [ ] İki kameradan aynı anda görüntü alın; her kareye zaman damgası ekleyin.
- [ ] Ortak veri yapısını kurun: `serit` (sapma, güven, zaman) ve `nesneler` (sınıf, güven, kutu, zaman).

## Takılırsanız
- **Web cam FPS'i düşük:** MJPG biçimini seçin, otomatik pozlamayı kapatın. Ayar adları için `v4l2-ctl -d AYGIT -l`
- **Kameralar birbirini görüyor:** AI Camera'yı öne, web cam'i arkaya ve yukarı alın.

## Hafta sonu
- [ ] Hedefe ulaşıldı mı? Denemeler `denemeler.csv` dosyasına yazıldı.
- [ ] Çalışan kod Git'e gönderildi.
- [ ] Ulaşılmadıysa nedeni ve gelecek haftaya kalan iş yazıldı.

[← Hafta 2](hafta-02.md) · [Ana sayfa](../README.md) · [Hafta 4 →](hafta-04.md)
