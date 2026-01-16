from storage import read_json, write_json
from datetime import datetime, timedelta


def get_due_cards(user_id):
    """
    Kullanıcının bugün çalışması gereken kartları belirler.
    Vadesi gelmiş (due_date <= bugün) ve kullanıcıya ait olan kartları filtreler.
    """
    cards = read_json("cards")
    decks = read_json("decks")
    srs_state = read_json("srs_state")

    # Kullanıcı izolasyonu: Sadece aktif kullanıcıya ait olan desteleri filtrele.
    user_deck_ids = [d["id"] for d in decks if d["user_id"] == user_id]

    today = datetime.now().date().isoformat()
    due_cards = []

    for srs in srs_state:
        # Tarihi gelmiş mi kontrol et.
        if srs["due_date"] <= today:
            card = next((c for c in cards if c["id"] == srs["card_id"]), None)
            if card and card["deck_id"] in user_deck_ids:
                due_cards.append({"card": card, "srs": srs})

    return due_cards


def update_srs(card_id, quality):
    """
    SM-2 Algoritmasına göre kartın yeni tekrar tarihini hesaplar.
    Ayrıca yapılan çalışmayı istatistikler için reviews.json dosyasına kaydeder.
    """
    srs_list = read_json("srs_state")
    srs = next((s for s in srs_list if s["card_id"] == card_id), None)

    if not srs:
        return None

    # Algoritma değişkenlerini hazırla
    q = quality
    ef = srs["ef"]
    repetition = srs["repetition"]
    interval = srs["interval_days"]

    # --- SM-2 Algoritması: EF Güncelleme Formülü ---
    ef = ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))
    if ef < 1.3:
        ef = 1.3  # Algoritma alt sınırı.

    # --- Başarı durumuna göre yeni tarih belirleme ---
    if q < 3:
        # Başarısız cevap: Kart en başa döner.
        repetition = 0
        interval = 1
    else:
        # Başarılı cevap: Aralık geometrik artar.
        if repetition == 0:
            interval = 1
        elif repetition == 1:
            interval = 6
        else:
            interval = round(interval * ef)
        repetition += 1

    # SRS verilerini güncelle
    srs["repetition"] = repetition
    srs["ef"] = round(ef, 2)
    srs["interval_days"] = interval
    srs["due_date"] = (datetime.now() + timedelta(days=interval)).date().isoformat()
    srs["last_quality"] = q

    write_json("srs_state", srs_list)

    # --- Raporlama İçin Kayıt Oluşturma (Çok Önemli) ---
    # Bu kısım Raporlar ekranındaki "Toplam Review" sayısını doldurur.
    reviews = read_json("reviews")

    # Not: srs_state içinde user_id yoksa, sisteme kayıtlı deste üzerinden buluyoruz.
    decks = read_json("decks")
    cards = read_json("cards")
    target_card = next((c for c in cards if c["id"] == card_id), None)
    target_deck = next((d for d in decks if d["id"] == target_card["deck_id"]), None) if target_card else None
    user_id = target_deck["user_id"] if target_deck else 1

    new_review = {
        "id": len(reviews) + 1,
        "user_id": user_id,
        "card_id": card_id,
        "quality": quality,
        "reviewed_at": datetime.now().isoformat()
    }
    reviews.append(new_review)
    write_json("reviews", reviews)

    return srs["due_date"]