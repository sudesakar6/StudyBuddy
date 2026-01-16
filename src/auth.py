import hashlib
import os
import secrets
from datetime import datetime
from storage import read_json, write_json

def hash_password(password, salt=None):
    """
    Kullanıcı parolalarını PBKDF2-HMAC algoritması kullanarak güvenli şekilde hashler.
    Her kullanıcı için benzersiz bir 'salt' değeri kullanarak 'Rainbow Table'
    saldırılarına karşı koruma sağlar.
    """
    if salt is None:
        salt = secrets.token_hex(16)

    hash_obj = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        100000
    )
    return hash_obj.hex(), salt

def register(email, password):
    """
    Sisteme yeni kullanıcı kaydı yapar. E-posta adresinin benzersiz (unique)
    olup olmadığını kontrol eder, şifreyi hashleyerek JSON veritabanına kaydeder.
    """
    users = read_json("users")

    for user in users:
        if user["email"] == email:
            print("Hata: Bu e-posta zaten kayıtlı!")
            return False

    pwd_hash, salt = hash_password(password)

    new_user = {
        "id": len(users) + 1,
        "email": email,
        "password_hash": pwd_hash,
        "salt": salt,
        "created_at": datetime.now().isoformat()
    }

    users.append(new_user)
    write_json("users", users)
    print(f"Kullanıcı başarıyla kaydedildi: {email}")
    return True

def login(email, password):
    """
    Kullanıcı giriş işlemlerini yönetir. Girilen e-posta ile kayıtlı salt değerini bulur,
    parolayı aynı algoritma ile tekrar hashleyerek veritabanındaki değerle karşılaştırır.
    """
    users = read_json("users")

    for user in users:
        if user["email"] == email:
            check_hash, _ = hash_password(password, user["salt"])
            if check_hash == user["password_hash"]:
                print(f"Giriş başarılı! Hoş geldin, {email}")
                return user

    print("Hata: E-posta veya şifre yanlış!")
    return None