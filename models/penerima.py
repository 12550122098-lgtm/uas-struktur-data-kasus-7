class Penerima:
    def __init__(self, id_penerima, nama, jumlah_keluarga, lokasi):
        self.id_penerima = id_penerima
        self.nama = nama
        self.jumlah_keluarga = jumlah_keluarga
        self.lokasi = lokasi
    def __str__(self):
            return f"{self.id_penerima} | {self.nama}"




