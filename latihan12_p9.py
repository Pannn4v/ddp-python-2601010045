# Latihan 12: Konversi Nilai Huruf dan Status Kelulusan dengan Function
# Pertemuan 9 - Dasar-Dasar Pemrograman (Function dalam Python)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

"""
Trace Table (Tabel Penelusuran) - Urutan Kondisi Benar (Menurun: 80 -> 70 -> 60 -> 50):
-----------------------------------------------------------------------------------------------------------
nilai | >= 80 | >= 70 | >= 60 | >= 50 | Return nilai_huruf | is_lulus(nilai) (nilai >= 60)
-----------------------------------------------------------------------------------------------------------
80    | True  | -     | -     | -     | "A"                | True
79    | False | True  | -     | -     | "B"                | True
60    | False | False | True  | -     | "C"                | True
59    | False | False | False | True  | "D"                | False
50    | False | False | False | True  | "D"                | False
49    | False | False | False | False | "E"                | False
-----------------------------------------------------------------------------------------------------------

Analisis Urutan Kondisi:
Apa yang terjadi jika kondisi `nilai >= 60` ditulis sebelum `nilai >= 80`?
Karena percabangan if-elif-else berhenti pada kondisi pertama yang bernilai True dan langsung
menjalankan `return`, maka nilai 80, 85, atau 100 akan memenuhi `nilai >= 60` terlebih dahulu
dan langsung mengembalikan "C". Cabang `nilai >= 80` (dan `nilai >= 70`) tidak akan pernah tercapai.
"""


def nilai_huruf(nilai):
    if nilai >= 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"


def is_lulus(nilai):
    return nilai >= 60


# Pengujian nilai batas (boundary testing): 80, 79, 60, 59, 50, 49
# Hasil pengujian:
# nilai_huruf(80) -> A | is_lulus(80) -> True
# nilai_huruf(79) -> B | is_lulus(79) -> True
# nilai_huruf(60) -> C | is_lulus(60) -> True
# nilai_huruf(59) -> D | is_lulus(59) -> False
# nilai_huruf(50) -> D | is_lulus(50) -> False
# nilai_huruf(49) -> E | is_lulus(49) -> False

for uji in (80, 79, 60, 59, 50, 49):
    print(f"nilai={uji} -> nilai_huruf: {nilai_huruf(uji)}, is_lulus: {is_lulus(uji)}")
