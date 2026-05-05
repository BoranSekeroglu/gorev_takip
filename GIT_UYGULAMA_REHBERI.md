# Git Bash Uygulama Rehberi

Bu rehber, sınıfta Git Bash üzerinden projeyi adım adım geliştirirken kullanılabilir.
Her adımda küçük bir kod parçası eklenir ve anlamlı bir commit yapılır.

---

## 1. Proje klasörünü oluşturma

```bash
mkdir gorev_takip
cd gorev_takip
git init
mkdir modeller servisler arayuz yardimcilar tests
touch main.py
touch modeller/__init__.py servisler/__init__.py arayuz/__init__.py yardimcilar/__init__.py
touch modeller/gorev.py servisler/gorev_servisi.py arayuz/konsol_arayuzu.py yardimcilar/hata_yonetimi.py
```

Commit:

```bash
git add .
git commit -m "Proje klasor yapisi olusturuldu"
```

Ne oldu?

- Projenin modüler klasör yapısı oluşturuldu.
- Henüz iş mantığı eklenmedi.
- Bu commit projenin başlangıç noktasıdır.

---

## 2. Görev modelini ekleme

`modeller/gorev.py` dosyasına `Gorev` sınıfı yazılır.

Commit:

```bash
git add modeller/gorev.py
git commit -m "Gorev modeli eklendi"
```

Ne oldu?

- Bir görevin başlık ve tamamlanma bilgisi tanımlandı.
- Encapsulation için private değişkenler kullanıldı.
- Boş görev başlığına karşı savunmacı programlama eklendi.

---

## 3. Görev servisini ekleme

`servisler/gorev_servisi.py` dosyasına `GorevServisi` sınıfı yazılır.

Commit:

```bash
git add servisler/gorev_servisi.py
git commit -m "Gorev servisi eklendi"
```

Ne oldu?

- Görev ekleme, listeleme ve tamamlama iş mantığı eklendi.
- Model sınıfı ile servis sınıfı ayrıldı.
- Geçersiz görev numarasına karşı hata kontrolü yapıldı.

---

## 4. Hata yönetimi yardımcısını ekleme

`yardimcilar/hata_yonetimi.py` dosyasına hata yazdırma fonksiyonu eklenir.

Commit:

```bash
git add yardimcilar/hata_yonetimi.py
git commit -m "Hata yonetimi yardimcisi eklendi"
```

Ne oldu?

- Hata mesajları tek bir yardımcı fonksiyon üzerinden gösterildi.
- Tekrar eden hata yazdırma kodu azaltıldı.

---

## 5. Konsol arayüzünü ekleme

`arayuz/konsol_arayuzu.py` dosyasına kullanıcı menüsü yazılır.

Commit:

```bash
git add arayuz/konsol_arayuzu.py
git commit -m "Konsol arayuzu eklendi"
```

Ne oldu?

- Kullanıcıdan seçim alan menü eklendi.
- Görev ekleme, listeleme ve tamamlama işlemleri arayüzden çağrıldı.
- `try-except` ile hatalı girişler yakalandı.

---

## 6. Program başlangıç dosyasını ekleme

`main.py` dosyası yazılır.

Commit:

```bash
git add main.py
git commit -m "Program baslatma dosyasi eklendi"
```

Ne oldu?

- Servis ve arayüz nesneleri oluşturuldu.
- Programın başlangıç noktası tanımlandı.

Çalıştırma:

```bash
python main.py
```

---

## 7. Testleri ekleme

`tests/test_gorev_servisi.py` dosyasına basit pytest testleri yazılır.

Commit:

```bash
git add tests/test_gorev_servisi.py requirements.txt
git commit -m "Gorev servisi testleri eklendi"
```

Ne oldu?

- Görev ekleme test edildi.
- Boş görev başlığı kontrol edildi.
- Görev tamamlama test edildi.
- Geçersiz görev numarası test edildi.

Test:

```bash
pip install -r requirements.txt
pytest
```

---

## 8. Git geçmişini inceleme

```bash
git log --oneline
```

Ne gösterilir?

- Her commit yazılımın bir gelişim adımıdır.
- Büyük ve tek commit yerine küçük, anlamlı commitler tercih edilmelidir.

---

## Önerilen commit mesajları

```text
Proje klasor yapisi olusturuldu
Gorev modeli eklendi
Gorev servisi eklendi
Hata yonetimi yardimcisi eklendi
Konsol arayuzu eklendi
Program baslatma dosyasi eklendi
Gorev servisi testleri eklendi
```
