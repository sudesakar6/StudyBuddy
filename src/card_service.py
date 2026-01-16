from storage import read_json, write_json
from datetime import datetime


def add_card(deck_id, front, back):
    """
    Belirli bir çalışma destesi altına yeni bir kart (flashcard) tanımlar.
    Kart oluşturulurken sistem otomatik olarak benzersiz bir ID atar ve
    ilgili kart için Aralıklı Tekrar (SRS) sürecini başlatır.
    """
    cards = read_json("cards")

    # Sistemdeki en yüksek ID değerini bularak çakışmayan yeni bir ID üretir.
    new_id = 1 if not cards else max(c["id"] for c in cards) + 1

    new_card = {
        "id": new_id,
        "deck_id": deck_id,
        "front": front,
        "back": back,
        "created_at": datetime.now().isoformat()
    }

    cards.append(new_card)
    write_json("cards", cards)

    # Her yeni kart, SM-2 algoritmasına dahil edilmesi için ilk SRS kaydıyla birlikte oluşturulur.
    _create_initial_srs(new_id)
    print(f"\nBaşarılı: Kart eklendi (ID: {new_id})")


def _create_initial_srs(card_id):
    """
    Yeni oluşturulan bir kart için SM-2 (SuperMemo-2) algoritması başlangıç değerlerini atar.
    Başlangıç Kolaylık Faktörü (EF) standart olarak 2.5 kabul edilir ve kart
    hemen çalışılacak şekilde (due_date) planlanır.
    """
    srs_data = read_json("srs_state")

    new_srs = {
        "card_id": card_id,
        "repetition": 0,
        "interval_days": 0,
        "ef": 2.5,
        "due_date": datetime.now().date().isoformat()
    }

    srs_data.append(new_srs)
    write_json("srs_state", srs_data)


def list_cards_in_deck(deck_id):
    """
    Veritabanındaki tüm kartlar arasından sadece seçilen desteye ait olanları
    filtreler ve kullanıcıya listeler.
    """
    cards = read_json("cards")
    deck_cards = [c for c in cards if c["deck_id"] == deck_id]

    if not deck_cards:
        print("\nBu destede henüz kart bulunmuyor.")
        return

    print(f"\n--- Deste (ID: {deck_id}) İçindeki Kartlar ---")
    for c in deck_cards:
        print(f"ID: {c['id']} | Soru: {c['front']} | Cevap: {c['back']}")