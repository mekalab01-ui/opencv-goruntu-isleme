# 🖼️ OpenCV ile Görüntü İşleme Dersleri

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)

Python ve OpenCV kullanarak görüntü işlemenin temellerini adım adım öğrendiğim workshop dersleri.
Her ders tek başına çalışan bir Python dosyasıdır.

## 📚 Dersler

| # | Ders | Konular |
|---|------|---------|
| 00 | [Kurulum Testi](dersler/00_kurulum_testi.py) | Ortam kontrolü, sürüm bilgileri, ilk pencere |
| 01 | [Dijital Görüntünün Anatomisi](dersler/01_goruntu_anatomisi.py) | `shape`, kanal, piksel, `dtype`, BGR kanallarını ayırma |
| 02 | [Resim, Video ve Kamera](dersler/02_resim_video_kamera.py) | `imread`, `imshow`, `VideoCapture`, ayna görüntüsü |
| 03 | [ROI, Döndürme, Zoom](dersler/03_roi_dondurme_zoom.py) | ROI seçimi, bölgesel bulanıklık, `warpAffine`, dijital zoom |
| 04 | [Aritmetik ve Canlı Filigran](dersler/04_aritmetik_filigran.py) | Taşma vs doyma, `cv2.add`, `addWeighted`, klavye kontrolü |
| 05 | [Video Kaydı ve Kenar Tespiti](dersler/05_video_kayit_kenar_tespiti.py) | `Canny`, `GaussianBlur`, `VideoWriter`, MP4 kaydı |
| 06 | [Histogram Analizi](dersler/06_histogram_analizi.py) | `calcHist`, histogram çizimi, pozlama/kontrast teşhisi, `convertScaleAbs` |
## ⚙️ Kurulum

```bash
git clone https://github.com/mekalab01-ui/opencv-goruntu-isleme.git
cd opencv-goruntu-isleme
pip install -r requirements.txt
python dersler/00_kurulum_testi.py
```

> Dersleri repo ana klasöründen çalıştırın (`python dersler/01_goruntu_anatomisi.py`), böylece `resim/` yolları doğru bulunur.
> Görsel bulunamazsa kodlar otomatik olarak yapay bir test görüntüsü üretir.
import cv2
import numpy as np

## 📁 Klasör Yapısı

```
opencv-goruntu-isleme/
├── dersler/        # Ders kodları
├── resim/          # Örnek görseller (renk.gif vb.)
├── ciktilar/       # Kaydedilen resim/video çıktıları
└── requirements.txt
```

## 💡 Öğrendiğim Temel Noktalar

- OpenCV renkleri **BGR** sırasıyla okur, RGB değil.
- NumPy indeksleme `[y, x]` (satır, sütun) sırasındadır.[_6_Ders.py](https://github.com/user-attachments/files/35580379/_6_Ders.py)

- `uint8` toplamada NumPy taşar (250+20=8), `cv2.add` ise 255'te doyar.

---
👤 **Oumar** · Mekatronik Mühendisi
