from modeller.gorev import Gorev


class GorevServisi:
    """Görev ekleme, listeleme ve tamamlama iş mantığını yönetir."""

    def __init__(self):
        self.__gorevler = []

    def gorev_ekle(self, baslik):
        gorev = Gorev(baslik)
        self.__gorevler.append(gorev)
        return gorev

    def gorevleri_getir(self):
        return self.__gorevler

    def gorev_tamamla(self, numara):
        if not isinstance(numara, int):
            raise TypeError("Görev numarası tam sayı olmalıdır.")

        if numara < 1 or numara > len(self.__gorevler):
            raise IndexError("Geçersiz görev numarası.")

        self.__gorevler[numara - 1].tamamla()

    def gorev_sayisi(self):
        return len(self.__gorevler)
