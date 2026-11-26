# Latihan 8: Menampilkan Deret Kelipatan 5 dan Jumlahnya
# Pertemuan 7/8 - Dasar-Dasar Pemrograman (Perulangan for dan range)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

# Menerima input batas bilangan n dari pengguna
n = int(input("Masukkan batas n: "))

total = 0
deret = []

# Perulangan for dengan step 5 mulai dari 5 sampai n
for i in range(5, n + 1, 5):
    deret.append(str(i))
    total += i

# Menampilkan deret bilangan kelipatan 5 dan total akumulasinya
print(" ".join(deret))
print(f"Jumlah: {total}")

"""
Trace Table (Tabel Penelusuran untuk n = 20):
----------------------------------------------------------------
Putaran / Iterasi | Variabel i | Badan Perulangan (total += i) | total
----------------------------------------------------------------
(awal)            | -          | Inisialisasi total = 0        | 0
1                 | 5          | total = 0 + 5                 | 5
2                 | 10         | total = 5 + 10                | 15
3                 | 15         | total = 15 + 15               | 30
4                 | 20         | total = 30 + 20               | 50
----------------------------------------------------------------
Output Deret : 5 10 15 20
Output Jumlah: 50
"""
