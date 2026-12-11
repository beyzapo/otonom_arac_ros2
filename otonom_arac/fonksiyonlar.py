"""Hafta 1-2'de yazılan otonom araç fonksiyonları.

Bu dosyada ROS yok, sadece düz Python var.
Node'lar bu fonksiyonları import edip kullanıyor.
"""


def hiz_kontrol(hiz, limit):
    """Hız limitin altındaysa NORMAL, 10 km/sa üstüne kadar UYARI, fazlası İHLAL."""
    if hiz <= limit:
        return "NORMAL"
    elif hiz <= limit + 10:
        return "UYARI"
    else:
        return "İHLAL"


def engel_karar(mesafe):
    """Engel 5 m'den yakınsa DUR, 15 m'den yakınsa YAVAŞLA, değilse DEVAM."""
    if mesafe < 5:
        return "DUR"
    elif mesafe < 15:
        return "YAVAŞLA"
    return "DEVAM"


def son_karar(hiz_durumu, engel_durumu):
    """İki fonksiyonun sonucunu birleştirip aracın son kararını verir.

    Önce engel kontrol ediliyor çünkü çarpmamak hızdan daha önemli.
    """
    if engel_durumu == "DUR":
        return "FREN"
    elif engel_durumu == "YAVAŞLA" or hiz_durumu == "İHLAL":
        return "YAVAŞLA"
    return "DEVAM"
