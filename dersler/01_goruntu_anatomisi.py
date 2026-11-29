"""
============================================================
 1. DERS · Uygulama 1 : DİJİTAL GÖRÜNTÜNÜN ANATOMİSİ
------------------------------------------------------------
 SORU: Bilgisayar bir fotoğrafa baktığında ne "görür"?
 CEVAP: Sayılardan oluşan bir matris. Başka hiçbir şey.

 Bu uygulamada bir görüntünün gerçekte ne olduğunu
 elimizle yoklayacağız: boyut, kanal, piksel, veri tipi.
============================================================
"""

import cv2
import numpy as np

# ----------------------------------------------------------
# 1) Görüntü yükle
#    imread renkleri BGR sırasıyla okur (RGB DEĞİL!).
#    OpenCV'nin en klasik "tuzağı" budur.
# ----------------------------------------------------------
YOL = "resim/renk.gif"
gorsel = cv2.imread(YOL)

if gorsel is None:
    print(f"[!] '{YOL}' okunamadı. Yerine yapay bir test görüntüsü üretiliyor.")
    gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)   # turuncu
    cv2.circle(gorsel, (200, 150), 60, (255, 0, 0), -1)              # mavi

# ----------------------------------------------------------
# 2) Matrisin künyesi
# ----------------------------------------------------------
yukseklik, genislik, kanal = gorsel.shape

print("=" * 55)
print(" GÖRÜNTÜNÜN KÜNYESİ")
print("=" * 55)
print(f"  Boyut (shape)   : {gorsel.shape}   ->  (satır, sütun, kanal)")
print(f"  Genişlik        : {genislik} piksel")
print(f"  Yükseklik       : {yukseklik} piksel")
print(f"  Kanal sayısı    : {kanal}   ->  B, G, R")
print(f"  Veri tipi       : {gorsel.dtype}  ->  her piksel 0-255 arası")
print(f"  Toplam piksel   : {gorsel.size:,} sayı "
      f"({genislik} x {yukseklik} x {kanal})")
print(f"  Bellekte        : {gorsel.nbytes / 1024:.1f} KB")

# ----------------------------------------------------------
# 3) TEK BİR PİKSELE bakalım
#    NumPy indeksleme sırası: [satır, sütun] yani [y, x]
#    Dikkat: matematikteki (x, y) sırasının TERSİ!
# ----------------------------------------------------------
y, x = yukseklik // 2, genislik // 2          # tam orta nokta
b, g, r = gorsel[y, x]

print("\n" + "=" * 55)
print(" ORTADAKİ TEK PİKSEL")
print("=" * 55)
print(f"  Konum           : (x={x}, y={y})")
print(f"  Değer           : B={b}  G={g}  R={r}")
print(f"  Not             : Bu 3 sayı, ekranda gördüğünüz o rengin TAMAMI.")

# ----------------------------------------------------------
# 4) Kanalları ayır ve tek tek göster
#    Her kanal aslında bir GRİ görüntüdür; o rengin
#    "ne kadar parlak" olduğunu tutar.
# ----------------------------------------------------------
mavi, yesil, kirmizi = cv2.split(gorsel)

print("\n" + "=" * 55)
print(" KANAL ORTALAMALARI (görüntüde hangi renk baskın?)")
print("=" * 55)
print(f"  Mavi   ortalama : {mavi.mean():6.1f}")
print(f"  Yeşil  ortalama : {yesil.mean():6.1f}")
print(f"  Kırmızı ortalama: {kirmizi.mean():6.1f}")

# Kanalları yan yana göstermek için gri görüntüleri 3 kanala çeviriyoruz
def griyi_renklendir(kanal_gorsel, renk_indeksi):
    """Tek kanalı, kendi renginde görünecek şekilde 3 kanala açar."""
    bos = np.zeros_like(kanal_gorsel)
    katmanlar = [bos, bos, bos]
    katmanlar[renk_indeksi] = kanal_gorsel
    return cv2.merge(katmanlar)

panel_ust = np.hstack([gorsel, griyi_renklendir(mavi, 0)])
panel_alt = np.hstack([griyi_renklendir(yesil, 1), griyi_renklendir(kirmizi, 2)])
panel = np.vstack([panel_ust, panel_alt])

# Etiketler
etiketler = [("ORIJINAL (BGR)", (10, 30)),
             ("MAVI KANAL", (genislik + 10, 30)),
             ("YESIL KANAL", (10, yukseklik + 30)),
             ("KIRMIZI KANAL", (genislik + 10, yukseklik + 30))]
for metin, konum in etiketler:
    cv2.putText(panel, metin, konum, cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (255, 255, 255), 2)

# ----------------------------------------------------------
# 5) Ekrana bas
# ----------------------------------------------------------
print("\n[i] Pencereyi kapatmak için herhangi bir tuşa basın.")
cv2.imshow("1. Ders - Goruntunun Anatomisi", panel)
cv2.waitKey(0)
cv2.destroyAllWindows()

# ============================================================
#  DENEYİN:
#   1. gorsel[y, x] = [0, 0, 255]  yazıp tek pikseli kırmızı yapın.
#   2. gorsel[100:150, 200:300] = [0, 255, 0] ile bir BÖLGEYİ boyayın.
#      (Bu, bir sonraki dersteki ROI kavramının ta kendisidir.)
#   3. print(gorsel[0:3, 0:3]) ile ham sayıları görün.
# ============================================================