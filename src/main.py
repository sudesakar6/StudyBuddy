import sys
from auth import register, login
import card_service
import deck_service
import review_service
import report_service
import utils  # Sistem olaylarını app.log dosyasına kaydetmek için kullanılan yardımcı modül

def main_menu():
    """
    Uygulamanın ana döngüsünü ve komut satırı arayüzünü (CLI) yönetir.
    Kullanıcı oturum durumuna göre dinamik menü seçenekleri sunar.
    """
    current_user = None # Oturum açmış olan kullanıcının bilgilerini tutar

    while True:
        print("\n--- StudyBuddy CLI v1.1 ---")

        # --- DURUM 1: OTURUM AÇILMAMIŞSA ---
        # Kullanıcı sadece kayıt olma, giriş yapma veya çıkış seçeneklerini görür.
        if not current_user:
            print("1. Kayıt Ol")
            print("2. Giriş Yap")
            print("0. Programı Kapat")

            choice = input("\nSeçiminiz: ")

            if choice == "1":
                email = input("E-posta: ")
                password = input("Şifre: ")
                register(email, password)
                utils.log_event(f"Yeni kullanıcı kaydı denendi: {email}")

            elif choice == "2":
                email = input("E-posta: ")
                password = input("Şifre: ")
                user = login(email, password)
                if user:
                    current_user = user
                    utils.log_event(f"Kullanıcı giriş yaptı: {email}")
                else:
                    utils.log_event(f"Hatalı giriş denemesi: {email}")

            elif choice == "0":
                sys.exit()

        # --- DURUM 2: OTURUM AÇILMIŞSA ---
        # Kullanıcı tüm uygulama özelliklerine (Deste, Kart, SRS, Raporlama) erişebilir.
        else:
            print(f"\n--- Oturum: {current_user['email']} ---")
            print("1. Deste Oluştur")
            print("2. Destelerimi Listele")
            print("3. Deste Sil")
            print("4. Kart İşlemleri (Ekle/Listele)")
            print("5. Bugün Çalış (SRS)")
            print("6. Raporları Gör (Son 7 Gün)")
            print("7. Oturumu Kapat")
            print("0. Programı Kapat")

            choice = input("\nSeçiminiz: ")

            if choice == "1":
                # Yeni bir çalışma alanı (deste) tanımlama süreci
                name = input("Deste Adı: ")
                desc = input("Açıklama: ")
                deck_service.create_deck(current_user["id"], name, desc)
                utils.log_event(f"Deste oluşturuldu: {name} (User: {current_user['id']})")

            elif choice == "2":
                # Giriş yapan kullanıcıya ait destelerin dökümü
                deck_service.list_decks(current_user["id"])

            elif choice == "3":
                # Mevcut bir destenin ve içindekilerin silinmesi
                try:
                    deck_id = int(input("Silinecek Deste ID: "))
                    deck_service.delete_deck(current_user["id"], deck_id)
                    utils.log_event(f"Deste silindi ID: {deck_id}")
                except ValueError:
                    print("Hata: Lütfen geçerli bir sayı girin.")

            elif choice == "4":
                # Belirli bir deste içine yeni soru-cevap kartları ekleme alt menüsü
                user_decks = deck_service.list_decks(current_user["id"])
                if user_decks:
                    try:
                        d_id = int(input("\nİşlem yapmak istediğiniz Deste ID: "))
                        if any(d["id"] == d_id for d in user_decks):
                            print("\n1. Kart Ekle")
                            print("2. Kartları Listele")
                            sub_choice = input("Seçiminiz: ")

                            if sub_choice == "1":
                                front = input("Soru (Ön Yüz): ")
                                back = input("Cevap (Arka Yüz): ")
                                card_service.add_card(d_id, front, back)
                                utils.log_event(f"Kart eklendi Deste ID: {d_id}")
                            elif sub_choice == "2":
                                card_service.list_cards_in_deck(d_id)
                        else:
                            print("Hata: Yetkisiz erişim veya geçersiz ID.")
                    except ValueError:
                        print("Hata: Geçersiz format.")

            elif choice == "5":
                # SM-2 algoritmasına göre bugün tekrar edilmesi gereken kartların getirilmesi
                due_list = review_service.get_due_cards(current_user["id"])
                if not due_list:
                    print("\nBugün çalışılacak kartınız bulunmuyor.")
                else:
                    print(f"\nBugün çalışılacak {len(due_list)} kart var.")
                    for item in due_list:
                        card = item["card"]
                        print(f"\nSORU: {card['front']}")
                        input("Cevabı görmek için Enter'a basın...")
                        print(f"CEVAP: {card['back']}")

                        try:
                            # Kullanıcının hatırlama kalitesine göre bir sonraki tekrar tarihi hesaplanır
                            q = int(input("Kalite Puanı (0:Hiç - 5:Mükemmel): "))
                            if 0 <= q <= 5:
                                next_date = review_service.update_srs(card["id"], q)
                                print(f"Kart güncellendi. Sonraki tekrar: {next_date}")
                                utils.log_event(f"SRS çalışması yapıldı. Kart ID: {card['id']}, Puan: {q}")
                            else:
                                print("Hata: Puan 0-5 arası olmalıdır.")
                        except ValueError:
                            print("Hata: Lütfen bir sayı girin.")

            elif choice == "6":
                # Kullanıcının son bir haftalık performans verilerinin özetlenmesi
                total, avg = report_service.get_last_7_days_stats(current_user["id"])
                print(f"\n--- SON 7 GÜN RAPORU ---")
                print(f"Toplam Yapılan Review: {total}")
                print(f"Ortalama Başarı Puanı: {avg}")

            elif choice == "7":
                # Mevcut oturum bilgilerinin temizlenmesi
                utils.log_event(f"Oturum kapatıldı: {current_user['email']}")
                current_user = None
                print("Oturum kapatıldı.")

            elif choice == "0":
                sys.exit()

if __name__ == "__main__":
    # Programın başlangıç noktası
    main_menu()