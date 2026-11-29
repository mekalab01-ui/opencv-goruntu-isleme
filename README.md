[README.md](https://github.com/user-attachments/files/35580532/README.md)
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
| 03 | [ROI, Döndürme, Zoom](dersler/03_roi_dondurme_zoom.py) | ROI seçimi, bölgeseimport cv2
import numpy as np


def histogram_ciz(gri, genislik=256, yukseklik=200, renk=(80, 220, 255)):
    hist = cv2.calcHist([gri], [0], None, [256], [0, 256]).ravel()
    hist = cv2.normalize(hist, None, 0, yukseklik - 10, cv2.NORM_MINMAX).ravel()

    tuval = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)
    tuval[:] = (28, 24, 20)

    for i in range(0, genislik, 64):
        cv2.line(tuval, (i, 0), (i, yukseklik), (55, 50, 45), 1)

    bin_gen = genislik / 256.0
    for i in range(256):
        deger = int(hist[i])
        x = int(i * bin_gen)
        cv2.line(tuval, (x, yukseklik), (x, yukseklik - deger), renk, 1)

    cv2.rectangle(tuval, (0, 0), (genislik - 1, yukseklik - 1), (90, 85, 80), 1)
    return tuval


def histogram_yorumla(gri):
    ort = gri.mean()
    std = gri.std()

    if ort < 70:
        teshis = "KARANLIK - az pozlanmis"
    elif ort > 185:
        teshis = "PARLAK - yanmis olabilir"
    elif std < 40:
        teshis = "DUSUK KONTRAST - puslu"
    else:
        teshis = "IYI POZLANMIS"

    return teshis, ort, std


def ornek_uret(tip):
    temel = np.zeros((240, 320), dtype=np.uint8)
    for y in range(240):
        temel[y, :] = np.linspace(30, 220, 320).astype(np.uint8)
    cv2.circle(temel, (160, 120), 55, 240, -1)
    cv2.rectangle(temel, (20, 20), (90, 90), 15, -1)

    if tip == "karanlik":
        return cv2.convertScaleAbs(temel, alpha=0.35, beta=0)
    if tip == "parlak":
        return cv2.convertScaleAbs(temel, alpha=0.5, beta=140)
    if tip == "dusuk_kontrast":
        return cv2.convertScaleAbs(temel, alpha=0.30, beta=95)
    return temel


if __name__ == "__main__":
    print("=" * 62)
    print(" HİSTOGRAM TEŞHİSİ")
    print("=" * 62)

    paneller = []
    for tip in ["karanlik", "dusuk_kontrast", "normal", "parlak"]:
        gri = ornek_uret(tip)
        teshis, ort, std = histogram_yorumla(gri)
        print(f"  {tip:16} ->  ortalama={ort:6.1f}  std={std:5.1f}   {teshis}")

        gri3 = cv2.cvtColor(cv2.resize(gri, (256, 200)), cv2.COLOR_GRAY2BGR)
        cv2.putText(gri3, tip, (8, 22), cv2.FONT_HERSHEY_SIMPLEX,
                    0.55, (0, 255, 255), 2)

        hist_gorsel = histogram_ciz(gri)
        cv2.putText(hist_gorsel, teshis, (8, 20), cv2.FONT_HERSHEY_SIMPLEX,
                    0.42, (200, 255, 200), 1)

        paneller.append(np.vstack([gri3, hist_gorsel]))

    panel = np.hstack(paneller)
    print("\n[i] Üst sıra: görüntü   |   Alt sıra: histogramı")
    print("[i] Kapatmak için herhangi bir tuşa basın.")
    cv2.imshow("3. Ders - Histogram Analizi", panel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()l bulanıklık, `warpAffine`, dijital zoom |
| 04 | [Aritmetik ve Canlı Filigran](dersler/04_aritmetik_filigran.py) | Taşma vs doyma, `cv2.add`, `addWeighted`, klavye kontrolü |
| 05 | [Video Kaydı ve Kenar Tespiti](dersler/05_video_kayit_kenar_tespiti.py) | `Canny`, `GaussianBlur`, `VideoWriter`, MP4 kaydı |
| 06 | [Histogram Anal[requirements.txt](https://github.com/user-attachments/files/35580533/requirements.txt)[_6_Ders.py](https://github.com/user-attachments/files/35580537/_6_Ders.py)

izi](dersler/06_histogram_analizi.py) | `calcHist`, histogram çizimi, pozlama/kontrast teşhisi, `convertScaleAbs` |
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
