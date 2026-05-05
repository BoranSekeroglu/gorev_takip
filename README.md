# Görev Takip Sistemi

Bu mini proje, Git Bash üzerinden adım adım geliştirme göstermek için hazırlanmıştır.
Proje; modülerlik, OOP, encapsulation, savunmacı programlama, hata yönetimi, test ve Git commit mantığını gösterir.

## Çalıştırma

```bash
python main.py
```

## Testleri çalıştırma

```bash
pip install -r requirements.txt
pytest
```

## Proje Yapısı

```text
gorev_takip/
├── main.py
├── modeller/
│   └── gorev.py
├── servisler/
│   └── gorev_servisi.py
├── arayuz/
│   └── konsol_arayuzu.py
├── yardimcilar/
│   └── hata_yonetimi.py
└── tests/
    └── test_gorev_servisi.py
```

## Sınıflar ve Sorumluluklar

- `Gorev`: Tek bir görevin başlığını ve tamamlanma durumunu tutar.
- `GorevServisi`: Görev ekleme, listeleme ve tamamlama iş mantığını yürütür.
- `KonsolArayuzu`: Kullanıcıdan veri alır ve servis sınıfını çağırır.
- `hata_yonetimi.py`: Hata mesajlarını standart biçimde gösterir.
- `main.py`: Programın başlangıç noktasıdır.

## SOLID Açısından

Bu proje özellikle Single Responsibility Principle mantığını gösterir:

- Model sadece veri davranışını tutar.
- Servis sadece iş mantığını yönetir.
- Arayüz sadece kullanıcı etkileşimini yönetir.
- Hata yönetimi ayrı bir yardımcı modüldür.
