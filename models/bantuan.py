class Bantuan:
    """ADT Bantuan. Key Hash Table: id_bantuan."""

    def __init__(self, id_bantuan, jenis, jumlah, satuan):
        self.id_bantuan = id_bantuan        # contoh: "B001"
        self.jenis = jenis                  # beras, selimut, obat, ...
        self.jumlah = jumlah
        self.satuan = satuan                # kg, pcs, dus, ...

    def __str__(self):
        return f"{self.id_bantuan} | {self.jenis} | {self.jumlah} {self.satuan}"
