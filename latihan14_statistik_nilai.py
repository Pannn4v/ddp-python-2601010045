# Latihan 14: Statistik Nilai Mahasiswa dengan List
# Pertemuan 9 - Dasar-Dasar Pemrograman (Array / List dalam Python)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

"""
Trace Table (Tabel Penelusuran):
--------------------------------------------------------------------------------------
Input (jumlah=4, nilai=[80, 65, 90, 45])
--------------------------------------------------------------------------------------
sum(nilai) = 280 | len(nilai) = 4 | rata = 70.00
x  | x > 70.00 | di_atas_rata
80 | True      | 1
65 | False     | 1
90 | True      | 2
45 | False     | 2
--------------------------------------------------------------------------------------
Output: [80, 65, 90, 45], Tertinggi 90, Terendah 45, Rata-rata 70.00, Di atas rata-rata 2
"""

jumlah = int(input("Masukkan jumlah mahasiswa: "))
nilai = []

for i in range(1, jumlah + 1):
    n = int(input(f"Masukkan nilai mahasiswa ke-{i}: "))
    nilai.append(n)

tertinggi = max(nilai)
terendah = min(nilai)
rata_rata = sum(nilai) / len(nilai)

di_atas_rata = 0
for x in nilai:
    if x > rata_rata:
        di_atas_rata += 1

print(
    f"{nilai}, Tertinggi {tertinggi}, Terendah {terendah}, "
    f"Rata-rata {rata_rata:.2f}, Di atas rata-rata {di_atas_rata}"
)
