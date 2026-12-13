class Penerima:
    """ADT Penerima/Korban. Key BST: id_penerima."""

    def __init__(self, id_penerima, nama, jumlah_keluarga, lokasi):
        self.id_penerima = id_penerima      # contoh: "P001"
        self.nama = nama                    # nama/kode simulasi
        self.jumlah_keluarga = jumlah_keluarga
        self.lokasi = lokasi                # lokasi simulasi

    def __str__(self):
        return f"{self.id_penerima} | {self.nama} | {self.jumlah_keluarga} anggota | {self.lokasi}"
