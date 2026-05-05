gorevler = []

def gorev_ekle(baslik):
    gorev = {
        "baslik": baslik,
        "tamamlandi": False
    }
    gorevler.append(gorev)

gorev_ekle("Ders notlarını hazırla")
print(gorevler)