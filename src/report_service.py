from storage import read_json
from datetime import datetime, timedelta


def get_last_7_days_stats(user_id):
    """
    Belirli bir kullanıcının son bir hafta içindeki çalışma performansını analiz eder.
    Toplam çalışma sayısını ve hatırlama kalitesinin ortalamasını hesaplayarak döner.
    """
    reviews = read_json("reviews")

    # Analiz penceresini belirlemek için güncel tarihten 7 gün öncesini hesaplar.
    seven_days_ago = datetime.now() - timedelta(days=7)

    # Veritabanındaki tüm kayıtlar arasından sadece ilgili kullanıcıya ait olan
    # ve belirlenen tarih aralığında kalanları filtreler.
    user_reviews = [
        r for r in reviews
        if r["user_id"] == user_id and
           datetime.fromisoformat(r["reviewed_at"]) >= seven_days_ago
    ]

    total_reviews = len(user_reviews)
    if total_reviews == 0:
        return 0, 0

    # Kullanıcının kartlara verdiği kalite puanlarının (0-5) aritmetik ortalamasını hesaplar.
    avg_quality = sum(r["quality"] for r in user_reviews) / total_reviews
    return total_reviews, round(avg_quality, 2)