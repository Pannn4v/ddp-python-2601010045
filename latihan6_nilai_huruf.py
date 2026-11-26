# Latihan 6: Konversi Nilai Huruf dan Status Kelulusan
# Pertemuan 7 - Dasar-Dasar Pemrograman (Percabangan if-elif-else)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

# Menerima input nilai dari pengguna
nilai = int(input("Masukkan nilai (0-100): "))

# Validasi rentang nilai menggunakan percabangan bersarang / chained comparison
if 0 <= nilai <= 100:
    # Penentuan nilai huruf secara berurutan dari batas tertinggi ke terendah
    if nilai >= 80:
        huruf = "A"
        status = "LULUS"
    elif nilai >= 70:
        huruf = "B"
        status = "LULUS"
    elif nilai >= 60:
        huruf = "C"
        status = "LULUS"
    else:
        huruf = "D"
        status = "TIDAK LULUS"
    
    print(f"Huruf {huruf}, {status}")
else:
    print("Nilai tidak valid. Masukkan angka 0 sampai 100.")

"""
Trace Table (Tabel Penelusuran):
---------------------------------------------------------------------------------------------------------
Nilai Uji | Rentang Valid (0-100) | Kondisi Huruf / Blok     | Nilai Huruf | Status Kelulusan | Output
---------------------------------------------------------------------------------------------------------
80        | True                  | nilai >= 80 (True)       | A           | LULUS            | Huruf A, LULUS
79        | True                  | nilai >= 70 (True)       | B           | LULUS            | Huruf B, LULUS
60        | True                  | nilai >= 60 (True)       | C           | LULUS            | Huruf C, LULUS
59        | True                  | else (nilai < 60)        | D           | TIDAK LULUS      | Huruf D, TIDAK LULUS
105       | False                 | else utama (luar range)  | -           | -                | Nilai tidak valid. Masukkan angka 0 sampai 100.
---------------------------------------------------------------------------------------------------------
"""
