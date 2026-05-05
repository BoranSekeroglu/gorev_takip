from yardimcilar.hata_yonetimi import hata_yazdir


class KonsolArayuzu:
    """Kullanıcı ile etkileşimi sağlayan konsol arayüzü."""

    def __init__(self, gorev_servisi):
        self.gorev_servisi = gorev_servisi

    def menu_goster(self):
        print("\n--- Görev Takip Sistemi ---")
        print("1. Görev Ekle")
        print("2. Görevleri Listele")
        print("3. Görev Tamamla")
        print("4. Çıkış")

    def baslat(self):
        while True:
            self.menu_goster()
            secim = input("Seçiminiz: ")

            try:
                if secim == "1":
                    baslik = input("Görev başlığı: ")
                    self.gorev_servisi.gorev_ekle(baslik)
                    print("Görev eklendi.")

                elif secim == "2":
                    self.gorevleri_listele()

                elif secim == "3":
                    numara = int(input("Tamamlanacak görev numarası: "))
                    self.gorev_servisi.gorev_tamamla(numara)
                    print("Görev tamamlandı.")

                elif secim == "4":
                    print("Programdan çıkılıyor.")
                    break

                else:
                    print("Geçersiz seçim.")

            except ValueError as hata:
                hata_yazdir(hata)
            except IndexError as hata:
                hata_yazdir(hata)
            except TypeError as hata:
                hata_yazdir(hata)
            except Exception as hata:
                hata_yazdir(f"Beklenmeyen hata: {hata}")

    def gorevleri_listele(self):
        gorevler = self.gorev_servisi.gorevleri_getir()

        if len(gorevler) == 0:
            print("Kayıtlı görev yok.")
            return

        for i, gorev in enumerate(gorevler, start=1):
            print(f"{i}. {gorev}")
