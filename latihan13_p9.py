# Latihan 13: Kalkulator Menu Berulang dengan Function
# Pertemuan 9 - Dasar-Dasar Pemrograman (Function dalam Python)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

"""
Trace Table (Tabel Penelusuran):
--------------------------------------------------------------------------------------
Menu | a   | b | Function Dipanggil | Return | Output Terminal
--------------------------------------------------------------------------------------
1    | 10  | 5 | tambah(10, 5)      | 15.0   | Hasil: 15.0
2    | 10  | 5 | kurang(10, 5)      | 5.0    | Hasil: 5.0
3    | 10  | 5 | kali(10, 5)        | 50.0   | Hasil: 50.0
4    | 10  | 2 | bagi(10, 2)        | 5.0    | Hasil: 5.0
4    | 10  | 0 | bagi(10, 0)        | None   | Pembagian dengan nol tidak diizinkan
5    | -   | - | - (break)          | -      | Program selesai.
--------------------------------------------------------------------------------------
"""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return None
    return a / b


# Program utama
while True:
    print("\n=== KALKULATOR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "5":
        print("Program selesai.")
        break

    if pilihan not in ("1", "2", "3", "4"):
        print("Pilihan tidak valid.")
        continue

    a = float(input("Masukkan angka pertama: "))
    b = float(input("Masukkan angka kedua: "))

    if pilihan == "1":
        print(f"Hasil: {tambah(a, b)}")
    elif pilihan == "2":
        print(f"Hasil: {kurang(a, b)}")
    elif pilihan == "3":
        print(f"Hasil: {kali(a, b)}")
    elif pilihan == "4":
        hasil = bagi(a, b)
        if hasil is None:
            print("Pembagian dengan nol tidak diizinkan")
        else:
            print(f"Hasil: {hasil}")
