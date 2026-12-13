class Posko:
    """ADT Posko. Dipakai sebagai simpul (vertex) pada Graph."""

    def __init__(self, id_posko, nama, lokasi):
        self.id_posko = id_posko            # contoh: "K01"
        self.nama = nama
        self.lokasi = lokasi                # lokasi simulasi

    def __str__(self):
        return f"{self.id_posko} | {self.nama} | {self.lokasi}"
