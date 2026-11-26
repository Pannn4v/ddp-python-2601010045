# Latihan 5: Menentukan Bilangan Ganjil atau Genap
# Pertemuan 7 - Dasar-Dasar Pemrograman (Percabangan if-else)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

"""
Trace Table (Tabel Penelusuran):
--------------------------------------------------------------------------------------
Nilai Uji (Input) | Kondisi (bilangan % 2 == 0) | Jalur / Blok | Output Terminal
--------------------------------------------------------------------------------------
7                 | 7 % 2 == 0 -> False         | else         | 7 adalah bilangan ganjil
8                 | 8 % 2 == 0 -> True          | if           | 8 adalah bilangan genap
0                 | 0 % 2 == 0 -> True          | if           | 0 adalah bilangan genap
-3                | -3 % 2 == 0 -> False        | else         | -3 adalah bilangan ganjil
-4                | -4 % 2 == 0 -> True         | if           | -4 adalah bilangan genap
--------------------------------------------------------------------------------------
"""

# Menerima masukan bilangan bulat dari pengguna
bilangan = int(input("Masukkan sebuah bilangan bulat: "))

# Struktur percabangan dua arah (if-else) menggunakan operator modulus (%)
# Bilangan genap menghasilkan sisa bagi 0 saat dibagi 2, sedangkan bilangan ganjil menghasilkan sisa 1 (atau bukan 0)
if bilangan % 2 == 0:
    print(f"{bilangan} adalah bilangan genap")
else:
    print(f"{bilangan} adalah bilangan ganjil")
