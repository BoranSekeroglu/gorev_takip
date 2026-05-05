from servisler.gorev_servisi import GorevServisi


def test_gorev_eklenir():
    servis = GorevServisi()
    servis.gorev_ekle("Ders notlarını hazırla")
    assert servis.gorev_sayisi() == 1


def test_bos_gorev_eklenemez():
    servis = GorevServisi()
    try:
        servis.gorev_ekle("   ")
        assert False
    except ValueError:
        assert True


def test_gorev_tamamlanir():
    servis = GorevServisi()
    servis.gorev_ekle("Projeleri kontrol et")
    servis.gorev_tamamla(1)
    assert servis.gorevleri_getir()[0].tamamlandi_mi() is True


def test_gecersiz_gorev_numarasi():
    servis = GorevServisi()
    try:
        servis.gorev_tamamla(1)
        assert False
    except IndexError:
        assert True
