# Model eğitimi

Model AI Camera'nın içinde çalışır. Bu yüzden **eğitim görüntüleri de AI Camera ile** çekilir. Web cam şerit içindir, YOLO'da kullanılmaz.

Sorumlu: görüntü işleme. İkinci kişi: kontrol ve entegrasyon.

| Sürüm | Hafta | Amaç |
|---|---|---|
| v1 | 5 | İlk çalışan model |
| v2 | 7 | v1'in kaçırdığı kareler eklenir |
| v3 | 9 | Çıkmaz yol, park ve zor açılar |
| v4 | 11 | Son model |

## 1. Veriyi hazırlayın
Sınıf başına 200 görüntüyle başlayın, 400-500'e çıkın. %10 kadar nesnesiz pist görüntüsü ekleyin. Sınıf sırası `pist.yaml` ile aynı olmalı.

```bash
python3 araclar/etiket_kontrol.py ham/labels
python3 araclar/veri_ayir.py --goruntu ham/images --etiket ham/labels --cikti pist_v1
```

## 2. Eğitin (Colab, GPU)
`pist.yaml` içindeki `path` satırını veri klasörünüze göre değiştirin.

```python
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
model.train(data="pist.yaml", epochs=100, imgsz=640,
            batch=16, patience=20, fliplr=0.0)
```

`fliplr=0.0` tabelaların ters çevrilmesini önler. Bu kamera YOLO11n ve YOLOv8n'i destekler; YOLO26 ve daha büyük algılama modelleri çalışmaz.

## 3. Test edin
```python
model = YOLO("runs/detect/train/weights/best.pt")  # yol farklı olabilir
model.val(data="pist.yaml", split="test")
```
Hedef: mAP50 en az 0,90. Karışan sınıflara veri ekleyin.

## 4. Kameraya dönüştürün
Linux bilgisayar, Python 3.10-3.12 ve Java 17+ gerekir. Pi'de yapmayın.

```python
model.export(format="imx", data="pist.yaml")
```

`packerOut.zip` ve `labels.txt` dosyalarını Pi'ye kopyalayın. Kalibrasyon için doğrulama setinde 300'den fazla görüntü önerilir.

## 5. Pistte karşılaştırın
Her sınıf için 20 geçiş yapın. Yeni model daha kötüyse eskisine dönün. Her sürümün model dosyasını ayrı klasörde saklayın.

Kaynak: https://docs.ultralytics.com/integrations/sony-imx500
