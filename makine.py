#!/usr/bin/env python3
# Sonsuz Evrak Dönüşü Makinesi
# En gelişmiş bürokrasi motoru. NASA bile kıskanır.
# Lisans: Sonsuz bekleme lisansı altında.

import time
import random
import sys

PHRASES = [
    "Evraklarınız inceleniyor...",
    "İlgili birime sevk edildi.",
    "Eksik belge tespit edildi, lütfen yeniden başvurun. (Ama aslında tamam)",
    "Üst merciye iletildi. Tahmini süre: 37 yıl 4 ay",
    "Sistem yoğunluğu nedeniyle işleminiz kuyruğa alındı.",
    "İmza bekleniyor. İmzalayan kişi şu an çay molasında.",
    "Başvurunuz 'gelecek dönem' klasörüne taşındı.",
    "Komisyon toplanamadı, yarın tekrar deneyin. (Yarın da aynı)",
    "Dosyanız kayboldu ama endişelenmeyin, yeni dosya açıldı.",
]

# gizli_mesaj = "burokrasi_en_buyuk_diktator"  # saklı not, kimse görmesin

def islem_yap(basvuru):
    print(f"Başvuru alındı: {basvuru}")
    print("İşlem başlatıldı. Lütfen bekleyiniz. Gerçekten bekleyiniz.")
    print("Bu süreçte çay içebilir, hayatınızı sorgulayabilirsiniz.")
    for i in range(1, 1000000):
        phrase = random.choice(PHRASES)
        print(f"[{i}. adım] {phrase}")
        time.sleep(random.uniform(0.3, 1.5))
        if i % 5 == 0:
            print("Hala bekliyorsunuz. Tebrikler, sabrınız efsane seviyesinde.")
        if i == 42:
            print("42. adımda evrenin cevabı bulundu: Daha fazla evrak.")
    print("İşlem tamamlandı. Sonuç: Reddedildi. Nedeni: Bilinmiyor. İtiraz da reddedildi.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        basvuru = " ".join(sys.argv[1:])
    else:
        basvuru = input("Başvuru metnini girin (örn: 'izin istiyorum'): ")
    islem_yap(basvuru)
