# Latihan 11: Konversi Suhu dengan Function
# Pertemuan 9 - Dasar-Dasar Pemrograman (Function dalam Python)
# Nama   : Pandu Kusuma Utama
# NIM    : 2601010045
# Kelas  : SI PAGI2

"""
Trace Table (Tabel Penelusuran):
--------------------------------------------------------------------------------------
Input (c) | celcius_ke_fahrenheit(c)       | celcius_ke_kelvin(c) | Output Terminal
--------------------------------------------------------------------------------------
30        | (30 * 9 / 5) + 32 = 86.0       | 30 + 273.15 = 303.15 | Fahrenheit 86.00, Kelvin 303.15
0         | (0 * 9 / 5) + 32 = 32.0        | 0 + 273.15 = 273.15  | Fahrenheit 32.00, Kelvin 273.15
100       | (100 * 9 / 5) + 32 = 212.0     | 100 + 273.15 = 373.15| Fahrenheit 212.00, Kelvin 373.15
--------------------------------------------------------------------------------------
"""


def celcius_ke_fahrenheit(c):
    return (c * 9 / 5) + 32


def celcius_ke_kelvin(c):
    return c + 273.15


# Program utama
celcius = float(input("Masukkan suhu dalam Celcius: "))

fahrenheit = celcius_ke_fahrenheit(celcius)
kelvin = celcius_ke_kelvin(celcius)

print(f"Fahrenheit {fahrenheit:.2f}, Kelvin {kelvin:.2f}")
