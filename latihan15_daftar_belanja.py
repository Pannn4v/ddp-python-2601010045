# Latihan 15: Manajemen Daftar Belanja dengan List
# Pertemuan 9 - Dasar-Dasar Pemrograman (Array / List dalam Python)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

"""
Trace Table (Tabel Penelusuran):
--------------------------------------------------------------------------------------
Menu | Input       | Kondisi / Aksi          | Isi daftar          | Output Terminal
--------------------------------------------------------------------------------------
1    | "Gula"      | append("Gula")          | ["Gula"]            | Gula ditambahkan
1    | "Beras"     | append("Beras")         | ["Gula", "Beras"]   | Beras ditambahkan
4    | -           | daftar.sort()           | ["Beras", "Gula"]   | Daftar diurutkan
3    | -           | enumerate(daftar, 1)    | ["Beras", "Gula"]   | 1. Beras / 2. Gula
2    | "Teh"       | "Teh" in daftar -> False| ["Beras", "Gula"]   | Barang tidak ditemukan
5    | -           | break                   | ["Beras", "Gula"]   | Program selesai.
--------------------------------------------------------------------------------------
"""

daftar = []

while True:
    print("\n=== DAFTAR BELANJA ===")
    print("1. Tambah barang")
    print("2. Hapus barang")
    print("3. Tampilkan daftar")
    print("4. Urutkan daftar")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        barang = input("Masukkan nama barang: ")
        daftar.append(barang)
        print(f"{barang} ditambahkan ke daftar.")
    elif pilihan == "2":
        barang = input("Masukkan nama barang yang dihapus: ")
        if barang in daftar:
            daftar.remove(barang)
            print(f"{barang} dihapus dari daftar.")
        else:
            print("Barang tidak ditemukan")
    elif pilihan == "3":
        if len(daftar) == 0:
            print("Daftar belanja kosong.")
        else:
            for nomor, item in enumerate(daftar, start=1):
                print(f"{nomor}. {item}")
    elif pilihan == "4":
        daftar.sort()
        print("Daftar belanja telah diurutkan.")
    elif pilihan == "5":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid.")
