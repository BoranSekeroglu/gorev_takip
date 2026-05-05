from servisler.gorev_servisi import GorevServisi
from arayuz.konsol_arayuzu import KonsolArayuzu


def main():
    gorev_servisi = GorevServisi()
    arayuz = KonsolArayuzu(gorev_servisi)
    arayuz.baslat()


if __name__ == "__main__":
    main()
