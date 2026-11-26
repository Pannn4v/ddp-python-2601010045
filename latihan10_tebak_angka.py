# Latihan 10: Game Tebak Angka Rahasia
# Pertemuan 7/8 - Dasar-Dasar Pemrograman (Perulangan while & Kontrol Alur)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

# Inisialisasi angka rahasia antara 1 dan 50 di dalam variabel
angka_rahasia = 31
jumlah_tebakan = 0

# Perulangan while sampai tebakan bernilai benar
while True:
    tebakan = int(input("Tebakan: "))
    jumlah_tebakan += 1
    
    if tebakan == angka_rahasia:
        print(f"Benar! {jumlah_tebakan} kali tebakan")
        break
    elif tebakan < angka_rahasia:
        print("terlalu kecil")
    else:
        print("terlalu besar")
