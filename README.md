# Otonom Araç Takımı: 12 haftalık hazırlık

MEB Robot Yarışması, Otonom Araç kategorisi · 8 Şubat - 30 Nisan 2027

Bu hafta ne yapacağınızı görmek için aşağıdaki tablodan haftanızı açın. Her sayfada rol rol görevler, sık sorunlar ve hafta sonu hedefi var.

| Hafta | Tarih | Konu | Hafta sonu hedefi |
|---|---|---|---|
| [1](haftalar/hafta-01.md) | 8-14 Şubat | Ortak temel ve parça kontrolü | Herkes web cam'den video kaydedip Git'e kod gönderebiliyor. |
| [2](haftalar/hafta-02.md) | 15-21 Şubat | Motor sürme ve kamerada hazır model | Araç kodla ileri gidiyor, dönüyor, duruyor; hazır YOLO11n AI Camera'da çalışıyor. |
| [3](haftalar/hafta-03.md) | 22-28 Şubat | Montaj ve iki kameranın yerleşimi | İki kamera takılıyken araç 20×30×25 cm kutuya rahat sığıyor. |
| [4](haftalar/hafta-04.md) | 1-7 Mart | Şerit algılama ve veri çekimi | Şerit kararlı bulunuyor; tatilde etiketlenecek görüntüler hazır. |
| [5](haftalar/hafta-05.md) | 8-14 Mart | Ara tatil: etiketleme ve v1 eğitimi | v1 model eğitildi, test sonucu kaydedildi. |
| [6](haftalar/hafta-06.md) | 15-21 Mart | Viraj, butonla başlatma, trafik ışığı | 10 turun 9'unda şerit ihlali yok; 20 denemenin 19'unda yeşilden sonra 3 sn içinde kalkış. |
| [7](haftalar/hafta-07.md) | 22-28 Mart | Geçitler, tümsek ve v2 | 15-25 cm kala duruyor, 5,5 sn bekliyor; tümseği şerit ihlali olmadan geçiyor. |
| [8](haftalar/hafta-08.md) | 29 Mart-4 Nisan | Araç sollama | Üç farklı konumda 10 denemenin 8'i başarılı. |
| [9](haftalar/hafta-09.md) | 5-11 Nisan | Çıkmaz yol, park ve v3 | Her iki görevde 10 denemenin 8'i başarılı. |
| [10](haftalar/hafta-10.md) | 12-18 Nisan | Tam tur | 240 saniye içinde müdahalesiz tam tur. |
| [11](haftalar/hafta-11.md) | 19-25 Nisan | Zor koşullar ve son model | Art arda 5 turun 4'ü tamamlanıyor. |
| [12](haftalar/hafta-12.md) | 26-30 Nisan | Prova ve dondurma | Kod ve model dondurulmuş, yedeği alınmış. |

## Araçtaki görev paylaşımı

| Donanım | Görevi |
|---|---|
| **USB web cam** | Şerit, zemin geçit deseni ve durma mesafesi, park rengi |
| **Raspberry Pi AI Camera** | YOLO11n ile tabelalar ve araçlar; trafik ışığı |
| **Raspberry Pi 4B** | Görüntü işleme, karar, durum makinesi |
| **STM32F411** | Pi'den gelen komutla iki motoru sürme |

## Kurallar
- **Yalnızca kamera serbest.** Enkoder, IMU ve mesafe sensörü kullanılmaz. Kamera sayısında sınır yok.
- **OpenCV ve YOLO serbest**, ancak kontrol yazılımını takım kendisi yazar. Bu depodaki araçlar yalnızca test ve veri hazırlama içindir; şerit takibi, PID ve durum makinesi bilerek verilmemiştir.
- **Wi-Fi ve Bluetooth yarışta kapalı** olmalı.
- Bilgiler 2026 kılavuzuna göredir. 2027 kılavuzu çıkınca karşılaştırın: robot.meb.gov.tr

## Yardımcı araçlar

| Araç | Ne yapar |
|---|---|
| `araclar/motor_test.py` | STM32'ye komut gönderip motorları dener |
| `araclar/kayit.py` | Web cam'den video kaydeder, gerçek FPS'i ölçer |
| `araclar/etiket_kontrol.py` | Etiket hatalarını ve eksik sınıfları bulur |
| `araclar/veri_ayir.py` | Veriyi video bazında eğitim/doğrulama/test olarak ayırır |
| `araclar/deneme_ozeti.py` | Pist denemelerinin başarı oranını çıkarır |

Kurulum: `python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt`

Diğer sayfalar: [Model eğitimi](MODEL_EGITIMI.md) · [Mevcut koddaki sorunlar](MEVCUT_KOD.md)
