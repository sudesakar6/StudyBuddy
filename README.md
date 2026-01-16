# StudyBuddy CLI - Aralıklı Tekrar (SRS) Uygulaması

Bu proje, öğrencilerin çalışma kartlarını (flashcards) SM-2 algoritması kullanarak yönetmelerini ve verimli bir şekilde çalışmalarını sağlayan bir komut satırı arayüzü (CLI) uygulamasıdır.

## 🛠️ Teknik Özellikler
- **Programlama Dili:** Python 3.10+
- **Veri Saklama:** JSON tabanlı kalıcı depolama (src/data/ altında).
- **Güvenlik:** Kullanıcı parolaları hashlib (PBKDF2-HMAC) ve benzersiz salt kullanılarak korunur.
- **Algoritma:** Spaced Repetition (Aralıklı Tekrar) için SM-2 (SuperMemo-2) algoritması uygulanmıştır.

## 📁 Proje Yapısı
- **src/**: Tüm kaynak kodlar (main.py, auth.py, vb.).
  - **data/**: Kullanıcı, deste, kart ve çalışma geçmişi (reviews.json) verileri.
  - **logs/**: Uygulama günlükleri (app.log).
- **tests/**: Birim testleri (test_logic.py).
- **README.md**: Proje dökümantasyonu.

## 🚀 Çalıştırma Talimatları
1. **Gereksinimler:** Python 3.10+ yüklü olmalıdır. Harici kütüphane gerekmez.
2. **Uygulamayı Başlatma:** Proje ana dizinindeyken terminale şu komutu yazın:
   `python src/main.py`

## 🧪 Testlerin Çalıştırılması
Sistemin teknik doğruluğunu teyit etmek için:
`python -m unittest discover tests`

## 📊 Öne Çıkan Özellikler
- **Kullanıcı İzolasyonu:** Her kullanıcı sadece kendi verilerine erişebilir.
- **SM-2 Algoritması:** Başarı puanına göre dinamik tekrar tarihi hesaplama.
- **Raporlama:** Son 7 günün çalışma performansı analizi.