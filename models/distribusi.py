class Distribusi:
    """ADT Distribusi (satu catatan penyaluran bantuan)."""

    def __init__(self, id_distribusi, id_penerima, id_bantuan, tanggal, status="Terkirim"):
        self.id_distribusi = id_distribusi  # contoh: "D001"
        self.id_penerima = id_penerima
        self.id_bantuan = id_bantuan
        self.tanggal = tanggal              # format "YYYY-MM-DD"
        self.status = status                # Terkirim / Dibatalkan

    def __str__(self):
        return (f"{self.id_distribusi} | {self.id_penerima} | {self.id_bantuan} "
                f"| {self.tanggal} | {self.status}")
