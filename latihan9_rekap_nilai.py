# Latihan 9: Rekapitulasi Nilai Mahasiswa dengan Validasi While
# Pertemuan 7/8 - Dasar-Dasar Pemrograman (Perulangan & Validasi Input)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

# Menerima masukan jumlah mahasiswa
jumlah_mhs = int(input("Jumlah mahasiswa: "))

total = 0
jumlah_lulus = 0
tertinggi = None
terendah = None

for k in range(1, jumlah_mhs + 1):
    nilai = int(input(f"Nilai mahasiswa ke-{k}: "))
    
    # Validasi input menggunakan perulangan while (harus dalam rentang 0-100)
    while nilai < 0 or nilai > 100:
        print("Nilai tidak valid.")
        nilai = int(input(f"Nilai mahasiswa ke-{k} (0-100): "))
    
    total += nilai
    
    if nilai >= 60:
        jumlah_lulus += 1
        
    # Algoritma pencarian min-max manual tanpa menggunakan fungsi built-in max() dan min()
    if k == 1:
        tertinggi = nilai
        terendah = nilai
    else:
        if nilai > tertinggi:
            tertinggi = nilai
        if nilai < terendah:
            terendah = nilai

rata_rata = total / jumlah_mhs if jumlah_mhs > 0 else 0

print(f"Tertinggi {tertinggi}, Terendah {terendah}, Rata-rata {rata_rata:.2f}, Lulus {jumlah_lulus}")
