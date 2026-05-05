from yardimcilar.hata_yonetimi import hata_yazdir


class KonsolArayuzu:
    def __init__(self, gorev_servisi):
        self.gorev_servisi = gorev_servisi
        self.calisiyor = True

        self.komutlar = {
            "1": self.gorev_ekle,
            "2": self.gorevleri_listele,
            "3": self.gorev_tamamla,
            "4": self.cikis
        }

    def menu_goster(self):
        print("\n--- Gorev Takip Uygulamasi ---")
        print("1. Görev Ekle")
        print("2. Görevleri Listele")
        print("3. Görev Tamamla")
        print("4. Çıkış")

    def baslat(self):
        while self.calisiyor:
            self.menu_goster()
            secim = input("Seçiminiz: ")
            self.komut_calistir(secim)

    def komut_calistir(self, secim):
        try:
            komut = self.komutlar.get(secim)

            if komut is None:
                print("Geçersiz seçim.")
                return

            komut()

        except ValueError as hata:
            hata_yazdir(hata)

        except IndexError as hata:
            hata_yazdir(hata)

        except Exception as hata:
            hata_yazdir(f"Beklenmeyen hata: {hata}")

    def gorev_ekle(self):
        baslik = input("Görev başlığı: ")
        self.gorev_servisi.gorev_ekle(baslik)
        print("Görev eklendi.")

    def gorevleri_listele(self):
        gorevler = self.gorev_servisi.gorevleri_getir()

        if len(gorevler) == 0:
            print("Kayıtlı görev yok.")
            return

        for i, gorev in enumerate(gorevler, start=1):
            print(f"{i}. {gorev}")

        print(f"\nToplam görev sayısı: {len(gorevler)}")

    def gorev_tamamla(self):
        numara = int(input("Tamamlanacak görev numarası: "))
        self.gorev_servisi.gorev_tamamla(numara)
        print("Görev tamamlandı.")

    def cikis(self):
        print("Programdan çıkılıyor.")
        self.calisiyor = False