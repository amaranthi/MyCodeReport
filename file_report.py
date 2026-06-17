class LaporanFile:
    def __init__(self, nama_file, jumlah_baris, jumlah_fungsi):
        self.nama_file = nama_file
        self.jumlah_baris = jumlah_baris
        self.jumlah_fungsi = jumlah_fungsi

    def __str__(self):
        return (f"{self.nama_file} | "
                f"Baris: {self.jumlah_baris} | "
                f"Fungsi: {self.jumlah_fungsi}")