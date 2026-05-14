# Sony Iman Kurnia
# 552010125017
# 14 - Mei - 2026

import os

# Membersihkan terminal saat awal program dijalankan
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Input data mahasiswa
def input_data():
    data = []
    jumlah = int(input("Jumlah mahasiswa: "))

    for i in range(jumlah):
        print(f"\nMahasiswa ke-{i+1}")

        nama = input("Nama  : ")
        tugas = float(input("Nilai Tugas : "))
        uts = float(input("Nilai UTS   : "))
        uas = float(input("Nilai UAS   : "))

        mahasiswa = {
            "nama": nama,
            "tugas": tugas, 
            "uts": uts,
            "uas": uas,
            "akhir": 0
        }

        data.append(mahasiswa)

    return data

# Menghitung nilai akhir
def hitung_nilai(data):
    for mhs in data:
        nilai_akhir = (
            (0.3 * mhs["tugas"]) +
            (0.3 * mhs["uts"]) +
            (0.4 * mhs["uas"])
        )

        mhs["akhir"] = round(nilai_akhir, 2)

    return data

# Bubble Sort
def bubble_sort(data):
    n = len(data)

    print("\n=== Proses Bubble Sort ===")

    for i in range(n):
        for j in range(0, n - i - 1):

            if data[j]["akhir"] < data[j + 1]["akhir"]:
                data[j], data[j + 1] = data[j + 1], data[j]

        print(f"Iterasi {i+1}: ", end="")

        for mhs in data:
            print(f"{mhs['nama']}({mhs['akhir']})", end=" | ")

        print()

    return data

# Linear Search
def linear_search(data, target):
    for i in range(len(data)):
        if data[i]["akhir"] == target:
            return i
    return -1

# Menampilkan data
def tampilkan_data(data):
    print("\n=== DATA MAHASISWA ===")
    print("-" * 60)
    print(f"{'No':<5}{'Nama':<15}{'Tugas':<10}{'UTS':<10}{'UAS':<10}{'Akhir':<10}")
    print("-" * 60)

    for i, mhs in enumerate(data, start=1):
        print(f"{i:<5}{mhs['nama']:<15}{mhs['tugas']:<10}"
              f"{mhs['uts']:<10}{mhs['uas']:<10}{mhs['akhir']:<10}")

    print("-" * 60)

# Program utama
while True:

    clear_screen()

    print("PROGRAM PENGELOLAAN NILAI MAHASISWA")
    print("=" * 40)

    data = input_data()
    data = hitung_nilai(data)
    data = bubble_sort(data)

    tampilkan_data(data)

    # Pencarian nilai
    target = float(input("\nCari nilai akhir: "))

    posisi = linear_search(data, target)

    if posisi != -1:
        print(f"Nilai ditemukan pada posisi ke-{posisi + 1}")
        print(f"Nama Mahasiswa : {data[posisi]['nama']}")
    else:
        print("Nilai tidak ditemukan")

    # Mengulang program
    ulang = input("\nApakah ingin menghitung lagi? (y/t): ").lower()

    if ulang != 'y':
        print("\nProgram selesai. Terima kasih!")
        break