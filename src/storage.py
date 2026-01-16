import json
import os
from pathlib import Path


def read_json(file_name):
    """
    Belirtilen JSON dosyasını 'data' klasörü altından okur.
    Dosya mevcut değilse programın çökmesini engellemek için boş bir liste döner.
    """
    path = Path("data") / f"{file_name}.json"

    if not path.exists():
        return []

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def write_json(file_name, data):
    """
    Verileri JSON formatında diske kaydeder. 'Atomic Write' prensibini kullanarak
    yazma işlemi sırasında oluşabilecek elektrik kesintisi veya sistem çökmesi
    gibi durumlarda ana verinin bozulmasını (corruption) engeller.
    """
    # Veri klasörünün varlığını kontrol eder, yoksa oluşturur.
    os.makedirs("data", exist_ok=True)

    path = Path("data") / f"{file_name}.json"
    temp_path = Path("data") / f"{file_name}.tmp"

    # Veriyi önce geçici bir dosyaya (.tmp) yazar.
    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    # Yazma işlemi başarıyla tamamlandığında geçici dosyayı ana dosya ile değiştirir.
    os.replace(temp_path, path)