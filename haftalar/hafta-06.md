# 6. hafta: Viraj, butonla başlatma, trafik ışığı

**15-21 Mart 2027**

**Hafta sonu hedefi:** 10 turun 9'unda şerit ihlali yok; 20 denemenin 19'unda yeşilden sonra 3 sn içinde kalkış.

Planın en yoğun haftası. Sıra önemli: önce viraj, sonra kalkış.

## Birlikte
- [ ] Buton puanı 50, ilk denemede kalkış 50 puan. İkisini monitörsüz ve klavyesiz deneyin.
- [ ] Wi-Fi kapalı çalışmaya geçin: `dtoverlay=disable-wifi`
- [ ] 2027 başvuru tarihini kontrol edin.

## Mekanik ve elektronik
- [ ] Buton ve LED'i takın; programı açılışta `systemd` ile başlatın.
- [ ] Dolu ve yarı dolu bataryada PWM-hız tablosu çıkarın.
- [ ] Pi soğutmasını tam yükte deneyin.

## Görüntü işleme
- [ ] v1'i AI Camera'ya yükleyin, her sınıf için 20 geçiş yapın.
- [ ] Trafik ışığını AI Camera görüntüsünde HSV ile algılayın.
- [ ] Işığın parlayıp beyaza döndüğü durumu pozlamayı düşürerek deneyin.

## Kontrol ve entegrasyon
- [ ] Virajda hızı düşürün, PID'i yeniden ayarlayın.
- [ ] `BEKLE → KALK → ŞERİT_TAKİP` geçişlerini ekleyin.
- [ ] Bir nesneyi ancak son 5 karenin 3'ünde görülünce kabul edin.

## Takılırsanız
- **Araç kırmızıda kalkıyor:** Yalnızca yeşile bakmayın; önce kırmızıyı görmüş olma koşulu ekleyin.
- **Wi-Fi kapanınca bağlanamıyorsunuz:** Ethernet kablosuyla SSH kullanın.

## Hafta sonu
- [ ] Hedefe ulaşıldı mı? Denemeler `denemeler.csv` dosyasına yazıldı.
- [ ] Çalışan kod Git'e gönderildi.
- [ ] Ulaşılmadıysa nedeni ve gelecek haftaya kalan iş yazıldı.

[← Hafta 5](hafta-05.md) · [Ana sayfa](../README.md) · [Hafta 7 →](hafta-07.md)
