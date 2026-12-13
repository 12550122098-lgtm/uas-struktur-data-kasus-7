"""Generator data SIMULASI. Semua nama & lokasi fiktif/acak."""
import random
from models.penerima import Penerima
from models.bantuan import Bantuan
from models.distribusi import Distribusi
from models.relawan import Relawan
from models.posko import Posko
from structures.dynamic_array import DynamicArray

NAMA_DEPAN = ("Andi", "Budi", "Citra", "Deni", "Eka", "Fitri", "Gita", "Hadi",
              "Indra", "Joko", "Kiki", "Lina", "Maya", "Nanda", "Omar", "Putri",
              "Rani", "Sinta", "Tono", "Wati")
NAMA_BELAKANG = ("Saputra", "Wijaya", "Lestari", "Pratama", "Hidayat", "Utami",
                 "Nugroho", "Rahma", "Santoso", "Permata")
WILAYAH = ("Pekanbaru", "Kampar", "Siak", "Dumai", "Rohul", "Inhu", "Bengkalis")
JENIS_BANTUAN = (("Beras", "kg"), ("Mie Instan", "dus"), ("Air Mineral", "dus"),
                 ("Selimut", "pcs"), ("Tenda", "unit"), ("Obat-obatan", "paket"),
                 ("Minyak Goreng", "liter"), ("Pakaian", "paket"))
NAMA_POSKO = ("Alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel")

# jalur antarposko (id_a, id_b, jarak km) untuk 8 posko K01..K08
JALUR_POSKO = (("K01", "K02", 5), ("K01", "K03", 8), ("K02", "K04", 6),
               ("K03", "K04", 4), ("K03", "K05", 7), ("K04", "K06", 9),
               ("K05", "K06", 3), ("K06", "K07", 5), ("K07", "K08", 6),
               ("K05", "K08", 12))


def _lebar(n):
    return max(3, len(str(n)))


def generate_penerima(n):
    w = _lebar(n)
    hasil = DynamicArray()
    for i in range(1, n + 1):
        nama = random.choice(NAMA_DEPAN) + " " + random.choice(NAMA_BELAKANG)
        lokasi = random.choice(WILAYAH) + " - Zona " + str(random.randint(1, 5))
        hasil.append(Penerima(f"P{i:0{w}d}", nama, random.randint(1, 8), lokasi))
    return hasil


def generate_bantuan(n):
    w = _lebar(n)
    hasil = DynamicArray()
    for i in range(1, n + 1):
        jenis, satuan = random.choice(JENIS_BANTUAN)
        hasil.append(Bantuan(f"B{i:0{w}d}", jenis, random.randint(10, 500), satuan))
    return hasil


def generate_posko(n=8):
    hasil = DynamicArray()
    for i in range(1, n + 1):
        hasil.append(Posko(f"K{i:02d}", "Posko " + NAMA_POSKO[(i - 1) % len(NAMA_POSKO)],
                           random.choice(WILAYAH) + " - Zona " + str(random.randint(1, 5))))
    return hasil


def generate_relawan(n, posko):
    w = _lebar(n)
    hasil = DynamicArray()
    for i in range(1, n + 1):
        nama = random.choice(NAMA_DEPAN) + " " + random.choice(NAMA_BELAKANG)
        p = posko.get(random.randint(0, len(posko) - 1))
        hasil.append(Relawan(f"R{i:0{w}d}", nama, p.id_posko))
    return hasil


def generate_distribusi(n, penerima, bantuan):
    w = _lebar(n)
    hasil = DynamicArray()
    for i in range(1, n + 1):
        p = penerima.get(random.randint(0, len(penerima) - 1))
        b = bantuan.get(random.randint(0, len(bantuan) - 1))
        tanggal = f"2026-11-{random.randint(1, 14):02d}"
        hasil.append(Distribusi(f"D{i:0{w}d}", p.id_penerima, b.id_bantuan, tanggal))
    return hasil
