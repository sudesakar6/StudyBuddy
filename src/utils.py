import logging
import os

# Uygulama çalışma kayıtlarının (log) tutulacağı klasörün varlığını kontrol eder, yoksa oluşturur.
if not os.path.exists("logs"):
    os.makedirs("logs")

# Loglama sisteminin temel konfigürasyonu:
# Kayıtların 'logs/app.log' dosyasına, zaman damgası ve hata seviyesi ile birlikte yazılmasını sağlar.
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

def log_event(message):
    """
    Sistemde gerçekleşen önemli olayları (giriş, hata, veri kaydı vb.)
    zaman damgasıyla birlikte log dosyasına işler.
    """
    logging.info(message)

# Bu dosya doğrudan çalıştırıldığında (test amaçlı), log sisteminin aktif olduğunu doğrular.
if __name__ == "__main__":
    log_event("Sistem başlatıldı (Manuel Tetikleme)")