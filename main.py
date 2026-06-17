import os
import math
from file_report import LaporanFile

def hitung_statistik(path_file):
    with open(path_file, "r", encoding="utf-8") as file:
        lines = file.readlines()

    jumlah_baris = len(lines)

    jumlah_fungsi = 0
    for line in lines:
        if line.strip().startswith("def "):
            jumlah_fungsi += 1

    return jumlah_baris, jumlah_fungsi

def hitung_jarak(file_a, file_b):
    return math.sqrt(
        (file_a.jumlah_baris - file_b.jumlah_baris) ** 2 +
        (file_a.jumlah_fungsi - file_b.jumlah_fungsi) ** 2
    )

def simpan_laporan(data_laporan):
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("=== LAPORAN MYCODEREPORT ===\n\n")

        for laporan in data_laporan:
            file.write(
                f"{laporan.nama_file} | "
                f"Baris: {laporan.jumlah_baris} | "
                f"Fungsi: {laporan.jumlah_fungsi}\n"
            )

def main():
    direktori = input("Masukkan nama direktori: ")

    statistik_dict = {}
    daftar_laporan = []

    for nama_file in os.listdir(direktori):
        if nama_file.endswith(".py"):

            path = os.path.join(direktori, nama_file)

            jumlah_baris, jumlah_fungsi = hitung_statistik(path)

            statistik_dict[nama_file] = [
                jumlah_baris,
                jumlah_fungsi
            ]

            laporan = LaporanFile(
                nama_file,
                jumlah_baris,
                jumlah_fungsi
            )

            daftar_laporan.append(laporan)

            if jumlah_baris > 150:
                print(
                    f"PERINGATAN: File {nama_file} terlalu besar!"
                )

    daftar_laporan.sort(key=lambda x: x.jumlah_baris)

    print("\n=== HASIL LAPORAN ===")

    for laporan in daftar_laporan:
        print(laporan)

    print("\nDictionary Statistik:")
    print(statistik_dict)

    if len(daftar_laporan) >= 2:
        jarak = hitung_jarak(
            daftar_laporan[0],
            daftar_laporan[1]
        )

        print(
            f"\nJarak antara "
            f"{daftar_laporan[0].nama_file} dan "
            f"{daftar_laporan[1].nama_file}: "
            f"{jarak:.2f}"
        )

    simpan_laporan(daftar_laporan)

    print("\nLaporan berhasil disimpan ke report.txt")

if __name__ == "__main__":
    main()