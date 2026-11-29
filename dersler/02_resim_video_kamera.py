import cv2          # OpenCV kütüphanesi
import numpy as np  # Matematiksel matris kütüphanesi


def resim_alma():
    YOL = "resim/renk.gif"
    gorsel = cv2.imread(YOL)

    if gorsel is None:
        print("Görsel dosyası boş geldi, lütfen ayarlamayı yapın")
        gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1)  # turuncu
        cv2.circle(gorsel, (200, 150), 60, (0, 255, 0), -1)             # yeşil

    # Resmin künyesini elde etme
    yukseklik, genislik, kanal = gorsel.shape

    print("Görselin boyutları :", gorsel.shape)
    print("Görselin yüksekliği:", yukseklik)
    print("Görselin genişliği :", genislik)
    print("Görselin kanalı    :", kanal)

    cv2.imshow("1. Gorsel", gorsel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def kamera_alma():
    print("Kamera fonksiyonu çalışmaya başladı..")
    kamera = cv2.VideoCapture(0)
    if not kamera.isOpened():
        print("Kamera çalışmadı")
        return

    while True:
        ok, kare = kamera.read()
        if not ok:
            break
        kare = cv2.resize(kare, (400, 300))
        kare = cv2.flip(kare, 1)  # ayna görüntüsü
        cv2.imshow("Kamera Calisiyor ('q' ile cik)", kare)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kamera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    print("Görüntü İşleme Workshop --> Resim Video Kamera Uygulaması")
    resim_alma()
    kamera_alma()
