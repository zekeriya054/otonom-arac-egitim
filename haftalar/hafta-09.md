# 9. hafta: Çıkmaz yol, park ve v3

**5-11 Nisan 2027**

**Hafta sonu hedefi:** Her iki görevde 10 denemenin 8'i başarılı.

İki görev de 100 puan. Park alanı yaklaşık 28×40 cm.

## Birlikte
- [ ] Yeni modeli v2 ile aynı pistte karşılaştırın; kötüyse eskisine dönün.

## Mekanik ve elektronik
- [ ] Aracın park alanına girişindeki boşluğu ölçün.
- [ ] Kırmızı, mavi, yeşil alanların sırasını her denemede değiştirin.

## Görüntü işleme
- [ ] Çıkmaz yol tabelasını en az 80 cm'den algılayın.
- [ ] Kırmızı alanı HSV'de iki ton aralığıyla bulun (0 ve 180 civarı).
- [ ] Zor örnekleri ekleyip **v3'ü eğitin**.

## Kontrol ve entegrasyon
- [ ] Tabelada yavaşla, sağa dön, yeni şeridi web cam'de bulunca takibe geç.
- [ ] Parkta kırmızı alanın merkezine yönel; alan görüntünün altına ulaşınca dur.

## Takılırsanız
- **Kırmızı tabela park alanı sanılıyor:** Park rengini yalnızca web cam'in zemin bölgesinde arayın.
- **Araç alanı görünce duruyor, içeri girmiyor:** Durma noktasını görüntüde kaybolma çizgisine göre ayarlayın.

## Hafta sonu
- [ ] Hedefe ulaşıldı mı? Denemeler `denemeler.csv` dosyasına yazıldı.
- [ ] Çalışan kod Git'e gönderildi.
- [ ] Ulaşılmadıysa nedeni ve gelecek haftaya kalan iş yazıldı.

[← Hafta 8](hafta-08.md) · [Ana sayfa](../README.md) · [Hafta 10 →](hafta-10.md)
