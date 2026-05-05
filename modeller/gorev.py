class Gorev:
    """Tek bir görevi temsil eden model sınıfı."""

    def __init__(self, baslik):
        if not isinstance(baslik, str):
            raise TypeError("Görev başlığı metin olmalıdır.")

        if not baslik.strip():
            raise ValueError("Görev başlığı boş olamaz.")

        self.__baslik = baslik.strip()
        self.__tamamlandi = False

    def tamamla(self):
        """Görevi tamamlandı olarak işaretler."""
        self.__tamamlandi = True

    def baslik_getir(self):
        """Görev başlığını döndürür."""
        return self.__baslik

    def tamamlandi_mi(self):
        """Görev tamamlandıysa True döndürür."""
        return self.__tamamlandi

    def __str__(self):
        durum = "Tamamlandı" if self.__tamamlandi else "Bekliyor"
        return f"{self.__baslik} - {durum}"
