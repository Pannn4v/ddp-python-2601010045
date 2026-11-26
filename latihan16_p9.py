# Latihan 16: Function Pencarian dan Pembalikan List
# Pertemuan 9 - Dasar-Dasar Pemrograman (Array / List dalam Python)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2


def cari_nilai(data, x):
    for i in range(len(data)):
        if data[i] == x:
            return i
    return -1


def balik(data):
    hasil = []
    for i in range(len(data) - 1, -1, -1):
        hasil.append(data[i])
    return hasil


# Pengujian function
contoh_cari = [5, 8, 2]
print("cari_nilai([5, 8, 2], 8) ->", cari_nilai(contoh_cari, 8))
print("cari_nilai([5, 8, 2], 7) ->", cari_nilai(contoh_cari, 7))

asli = [1, 2, 3]
terbalik = balik(asli)
print("balik([1, 2, 3]) ->", terbalik)
print("List asli tetap  ->", asli)

"""
Trace Table untuk cari_nilai([5, 8, 2], 7):
--------------------------------------------------------------------------------------
Iterasi | i | data[i] | Kondisi (data[i] == 7) | Aksi
--------------------------------------------------------------------------------------
1       | 0 | 5       | 5 == 7 -> False        | Lanjut ke iterasi berikutnya
2       | 1 | 8       | 8 == 7 -> False        | Lanjut ke iterasi berikutnya
3       | 2 | 2       | 2 == 7 -> False        | Perulangan selesai
Akhir   | - | -       | -                      | return -1
--------------------------------------------------------------------------------------
"""
