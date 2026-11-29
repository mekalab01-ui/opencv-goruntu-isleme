
# 🖼️ OpenCV ile Görüntü İşleme Dersleri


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
    

## 📚 Dersler

| # | Ders | Konular |
|---|------|---------|
| 00 | [Kurulum Testi](dersler/00_kurulum_testi.py) | Ortam kontrolü, sürüm bilgileri, ilk pencere |
| 01 | [Dijital Görüntünün Anatomisi](dersler/01_goruntu_anatomisi.py) | `shape`, kanal, piksel, `dtype`, BGR kanallarını ayırma |
| 02 | [Resim, Video ve Kamera](dersler/02_resim_video_kamera.py) | `imread`, `imshow`, `VideoCapture`, ayna görüntüsü |
| 03 | [ROI, Döndürme, Zoom](dersler/03_roi_dondurme_zoom.py) | ROI seçimi, bölgesel bulanıklık, `warpAffine`, dijital zoom |
| 04 | [Aritmetik ve Canlı Filigran](dersler/04_aritmetik_filigran.py) | Taşma vs doyma, `cv2.add`, `addWeighted`, klavye kontrolü |
| 05 | [Video Kaydı ve Kenar Tespiti](dersler/05_video_kayit_kenar_tespiti.py) | `Canny`, `GaussianBlur`, `VideoWriter`, MP4 kaydı |

## ⚙️ Kurulum

```bash
git clone https://github.com/mekalab01-ui/opencv-goruntu-isleme.git
cd opencv-goruntu-isleme
pip install -r requirements.txt
python dersler/00_kurulum_testi.py
```

> Dersleri repo ana klasöründen çalıştırın (`python dersler/01_goruntu_anatomisi.py`), böylece `resim/` yolları doğru bulunur.
> Görsel bulunamazsa kodlar otomatik olarak yapay bir test görüntüsü üretir.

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
- NumPy indeksleme `[y, x]` (satır, sütun) sırasındadır.
- `uint8` toplamada NumPy taşar (250+20=8), `cv2.add` ise 255'te doyar.

---
👤 **Oumar** · Mekatronik Mühendisi
