class Relawan:
    """ADT Relawan."""

    def __init__(self, id_relawan, nama, id_posko):
        self.id_relawan = id_relawan        # contoh: "R001"
        self.nama = nama
        self.id_posko = id_posko

    def __str__(self):   
        return f"{self.id_relawan} | {self.nama} | Posko {self.id_posko}"
