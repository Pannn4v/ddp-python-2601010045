# Latihan 7: Menghitung Tarif Parkir Motor Kampus
# Pertemuan 7 - Dasar-Dasar Pemrograman (Percabangan)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

# Menerima masukan durasi parkir dan status kepemilikan kartu langganan
lama_parkir = int(input("Lama parkir (jam): "))
status_langganan = input("Status langganan (y/n): ").strip().lower()

# Evaluasi tarif parkir: langganan gratis, non-langganan Rp2000 untuk 2 jam pertama + Rp1000/jam berikutnya
if status_langganan == "y":
    biaya = 0
else:
    if lama_parkir <= 2:
        biaya = 2000
    else:
        biaya = 2000 + (lama_parkir - 2) * 1000

print(f"Biaya parkir: Rp{biaya}")

"""
Trace Table (Tabel Penelusuran):
------------------------------------------------------------------------------------------
Lama Parkir | Langganan | Kondisi Langganan | Evaluasi Durasi      | Biaya Parkir (Output)
------------------------------------------------------------------------------------------
5           | n         | False             | 2000 + (5-2)*1000    | Biaya parkir: Rp5000
5           | y         | True              | Bebas biaya          | Biaya parkir: Rp0
1           | n         | False             | lama_parkir <= 2     | Biaya parkir: Rp2000
2           | n         | False             | lama_parkir <= 2     | Biaya parkir: Rp2000
3           | n         | False             | 2000 + (3-2)*1000    | Biaya parkir: Rp3000
------------------------------------------------------------------------------------------
"""
