# 5. hafta: Ara tatil: etiketleme ve v1 eğitimi

**8-14 Mart 2027**

**Hafta sonu hedefi:** v1 model eğitildi, test sonucu kaydedildi.

Okullar tatil ve Ramazan Bayramı bu haftada. Bütün işler evden yapılabilir.

## Birlikte
- [ ] 12 Mart'a kadar etiketlemeyi bitirin, birbirinizin etiketlerinden 50'şer tane kontrol edin.

## Mekanik ve elektronik
- [ ] Görüntülerin üçte birini etiketleyin.
- [ ] Buton ve "hazır" LED'i için devre şeması çizin.

## Görüntü işleme
- [ ] Görüntülerin üçte birini etiketleyin.
- [ ] `python3 araclar/etiket_kontrol.py ham/labels`
- [ ] `python3 araclar/veri_ayir.py --goruntu ham/images --etiket ham/labels --cikti pist_v1`
- [ ] Colab'da v1'i eğitin ([model eğitimi](../MODEL_EGITIMI.md)).

## Kontrol ve entegrasyon
- [ ] Görüntülerin üçte birini etiketleyin.
- [ ] Durum makinesini çizin: durumlar, geçiş koşulları, zaman aşımları.
- [ ] Durum makinesini kayıtlı videoyla deneyin.

## Takılırsanız
- **Sonuç şüpheli derecede iyi (mAP 0,99):** Aynı videonun kareleri hem eğitimde hem testte olabilir.
- **Colab bağlantısı kopuyor:** Sonuçları Google Drive'a kaydedin.

## Hafta sonu
- [ ] Hedefe ulaşıldı mı? Denemeler `denemeler.csv` dosyasına yazıldı.
- [ ] Çalışan kod Git'e gönderildi.
- [ ] Ulaşılmadıysa nedeni ve gelecek haftaya kalan iş yazıldı.

[← Hafta 4](hafta-04.md) · [Ana sayfa](../README.md) · [Hafta 6 →](hafta-06.md)
