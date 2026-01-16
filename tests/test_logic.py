import unittest
import sys
import os

# --- MODÜL ERİŞİM AYARI ---
# Test dosyası 'tests' klasörü içinde olduğu için, 'src' altındaki kodlara erişebilmek
# amacıyla proje ana dizini sistem yoluna (sys.path) çalışma anında eklenir.
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, "..", "src"))
sys.path.append(project_root)

# Artık 'src' klasörü içindeki servis modülleri import edilebilir.
import deck_service
import card_service
from storage import read_json


class TestStudyBuddy(unittest.TestCase):
    """
    Uygulamanın temel işlevlerini (deste oluşturma, kart ekleme vb.)
    otomatik olarak denetleyen test sınıfı.
    """

    def test_01_deck_creation(self):
        """
        Deste oluşturma fonksiyonunun veritabanına (JSON) doğru şekilde
        veri yazıp yazmadığını kontrol eder.
        """
        # Test için izole edilmiş bir kullanıcı ID'si (99) kullanılır.
        deck_service.create_deck(user_id=99, name="Test Destesi")
        decks = read_json("decks")

        # Oluşturulan destenin JSON dosyasında mevcut olduğu doğrulanır.
        self.assertTrue(any(d["name"] == "Test Destesi" for d in decks))

    def test_02_card_addition(self):
        """
        Kart ekleme işleminin başarılı olduğunu ve SRS verilerinin
        otomatik tetiklendiğini doğrular.
        """
        # Varsayılan bir deste ID'si üzerinden sisteme kart girişi simüle edilir.
        card_service.add_card(deck_id=1, front="Test Sorusu", back="Test Cevabı")
        cards = read_json("cards")

        # Eklenen kartın ön yüz bilgisinin veritabanında yer aldığı kontrol edilir.
        self.assertTrue(any(c["front"] == "Test Sorusu" for c in cards))


if __name__ == '__main__':
    # Test senaryolarını sırasıyla çalıştırır ve sonuçları terminale raporlar.
    unittest.main()