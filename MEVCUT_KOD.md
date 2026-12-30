# Mevcut koddaki sorunlar

`robot_deep.py` ve STM32 `motorKontrol/Core/Src/main.c` incelendi. Dosyalar değiştirilmedi. Düzeltmek takımın işi; hafta sütunu ne zaman ele alınacağını gösterir.

| # | Sorun | Nerede | Etkisi | Hafta |
|---|---|---|---|---|
| 1 | Pi `L35,R35` gönderiyor, STM32 `M1:35` ve `M2:35` bekliyor | `robot_deep.py` 512, `main.c` 117-120 | Bu iki dosya birlikte kullanılırsa motorlar komutu tanımaz | 2 |
| 2 | Sol motorun geri ve dur kodu PA0/PA1 pinlerini yazıyor; sürücü PA1/PA2'ye bağlı | `main.c` 58-65 | Sol motor geri gitmez | 2 |
| 3 | STM32'de komut zaman aşımı yok | `main.c` ana döngü | Pi programı çökerse motorlar son hızda döner | 2 |
| 4 | Gelen komut uzunluğu denetlenmiyor (50 karakter) | `main.c` 137-138 | Bozuk veride bellek taşar | 2 |
| 5 | Şerit merkezi sağdayken kod sola dönüyor | `robot_deep.py` 398, 460-465 | Araç şeritten uzaklaşır (motorlar veya görüntü ters değilse) | 4 |
| 6 | Başlangıçta şerit görülmezse program çöküyor | `robot_deep.py` 383, 616 | 7 değer beklenirken 4 değer dönüyor | 4 |
| 7 | Şerit sonradan kaybolursa eski şerit bilgisi süresiz kullanılıyor | `robot_deep.py` `fit_polynomial` | Araç durmaz, görmeden sürer | 11 |
| 8 | Dönüş çok zayıf: sapma küçükken iki motor eşitleniyor | `robot_deep.py` PID ve `min_speed_diff` | Virajda geç tepki | 6 |

5 ve 6, kod bilgisayarda çalıştırılarak doğrulandı. Diğerleri kod okunarak bulundu; araçta deneyin.

## İki kamerayla değişecekler
- `cv2.VideoCapture` artık **web cam'i** açmalı. Kameranın sabit yolunu (`/dev/v4l/by-id/...`) kullanın.
- AI Camera ayrı bir iş parçacığında, `modlib` veya Picamera2 ile okunmalı.
- ROI ve perspektif noktaları web cam'in yeni açısına göre yeniden ölçülmeli.
