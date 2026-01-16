from storage import read_json, write_json


def create_deck(user_id, name, description=""):
    """
    Sistemde yeni bir çalışma destesi oluşturur. Her desteyi oluşturan
    kullanıcının 'user_id' değeriyle ilişkilendirerek veri güvenliğini sağlar.
    """
    decks = read_json("decks")

    # Mevcut desteler arasındaki en yüksek ID'yi bularak yeni bir benzersiz ID üretir.
    new_id = 1 if not decks else max(d["id"] for d in decks) + 1

    new_deck = {
        "id": new_id,
        "user_id": user_id,
        "name": name,
        "description": description
    }

    decks.append(new_deck)
    write_json("decks", decks)
    print(f"\nBaşarılı: '{name}' isimli deste oluşturuldu.")


def list_decks(user_id):
    """
    Kullanıcı izolasyonu prensibine uygun olarak, veritabanındaki tüm desteler
    arasından sadece aktif kullanıcıya ait olanları filtreler ve ekrana yazdırır.
    """
    decks = read_json("decks")

    user_decks = [d for d in decks if d["user_id"] == user_id]

    if not user_decks:
        print("\nHenüz bir desteniz bulunmuyor.")
        return []

    print("\n--- Desteleriniz ---")
    for d in user_decks:
        print(f"ID: {d['id']} | İsim: {d['name']} | Açıklama: {d['description']}")
    return user_decks


def delete_deck(user_id, deck_id):
    """
    Belirli bir desteyi sistemden siler. Silme işlemi sırasında hem deste ID'si
    hem de kullanıcı ID'si kontrol edilerek yetkisiz silme işlemleri engellenir.
    """
    decks = read_json("decks")

    new_decks = [d for d in decks if not (d["id"] == deck_id and d["user_id"] == user_id)]

    if len(decks) == len(new_decks):
        print("\nHata: Deste bulunamadı veya silme yetkiniz yok.")
    else:
        write_json("decks", new_decks)
        print(f"\nBaşarılı: ID {deck_id} olan deste silindi.")