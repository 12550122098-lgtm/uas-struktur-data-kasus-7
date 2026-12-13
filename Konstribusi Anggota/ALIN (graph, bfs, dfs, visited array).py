"""ORANG 3: Graph, BFS/DFS + CLI & integrasi menu.
Jalankan: python orang3.py
"""
import random
from umum import *
from orang1 import *
from orang2 import *


# ============================================================
# structures/graph.py
# ============================================================
class _Vertex:
    def __init__(self, id_vertex):
        self.id = id_vertex
        self.edges = LinkedList()               # isi: tuple (id_tetangga, bobot)


class Graph:
    """Graph dengan adjacency list (DynamicArray berisi _Vertex, tiap vertex
    punya LinkedList tetangga). Dipakai untuk keterhubungan antarposko.
    Graf utama proyek: tidak berarah dan berbobot (bobot = jarak km).
    """

    def __init__(self, berarah=False, berbobot=True):
        self.berarah = berarah
        self.berbobot = berbobot
        self._vertices = DynamicArray()

    def jenis(self):
        return (("Berarah" if self.berarah else "Tidak berarah") + " dan " +
                ("berbobot" if self.berbobot else "tidak berbobot"))

    def jumlah_vertex(self):
        return len(self._vertices)

    def _index_of(self, id_vertex):
        return self._vertices.cari_index(lambda v: v.id == id_vertex)

    def add_vertex(self, id_vertex):
        if self._index_of(id_vertex) != -1:
            return False
        self._vertices.append(_Vertex(id_vertex))
        return True

    def add_edge(self, a, b, bobot=1):
        ia, ib = self._index_of(a), self._index_of(b)
        if ia == -1 or ib == -1:
            raise ValueError("Simpul tidak ditemukan")
        if not self.berbobot:
            bobot = 1
        self._vertices.get(ia).edges.insert_last((b, bobot))
        if not self.berarah:
            self._vertices.get(ib).edges.insert_last((a, bobot))

    def bfs(self, awal):                         # O(V + E), memakai Queue
        mulai = self._index_of(awal)
        if mulai == -1:
            return None
        visited = self._buat_visited()
        antre = Queue()
        hasil = DynamicArray()
        visited.set(mulai, True)
        antre.enqueue(mulai)
        while not antre.is_empty():
            i = antre.dequeue()
            v = self._vertices.get(i)
            hasil.append(v.id)
            for tetangga, _ in v.edges:
                j = self._index_of(tetangga)
                if not visited.get(j):
                    visited.set(j, True)
                    antre.enqueue(j)
        return hasil

    def dfs(self, awal):                         # O(V + E), rekursif
        mulai = self._index_of(awal)
        if mulai == -1:
            return None
        visited = self._buat_visited()
        hasil = DynamicArray()
        self._dfs(mulai, visited, hasil)
        return hasil

    def _dfs(self, i, visited, hasil):
        visited.set(i, True)
        v = self._vertices.get(i)
        hasil.append(v.id)
        for tetangga, _ in v.edges:
            j = self._index_of(tetangga)
            if not visited.get(j):
                self._dfs(j, visited, hasil)

    def _buat_visited(self):
        visited = DynamicArray(max(1, len(self._vertices)))
        for _ in range(len(self._vertices)):
            visited.append(False)
        return visited

    def display(self):
        print(f"Jenis graf: {self.jenis()}")
        panah = "->" if self.berarah else "--"
        for v in self._vertices:
            teks = ""
            for tetangga, bobot in v.edges:
                bagian = f"{tetangga}({bobot})" if self.berbobot else str(tetangga)
                teks += (" | " if teks else "") + bagian
            print(f"  {v.id} {panah} {teks if teks else '-'}")


# ============================================================
# models/posko.py
# ============================================================
class Posko:
    """ADT Posko. Dipakai sebagai simpul (vertex) pada Graph."""

    def __init__(self, id_posko, nama, lokasi):
        self.id_posko = id_posko            # contoh: "K01"
        self.nama = nama
        self.lokasi = lokasi                # lokasi simulasi

    def __str__(self):
        return f"{self.id_posko} | {self.nama} | {self.lokasi}"


# ============================================================
# models/relawan.py
# ============================================================
class Relawan:
    """ADT Relawan."""

    def __init__(self, id_relawan, nama, id_posko):
        self.id_relawan = id_relawan        # contoh: "R001"
        self.nama = nama
        self.id_posko = id_posko

    def __str__(self):   
        return f"{self.id_relawan} | {self.nama} | Posko {self.id_posko}"


# ============================================================
# data/generator.py
# ============================================================
"""Generator data SIMULASI. Semua nama & lokasi fiktif/acak."""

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


# ============================================================
# services/sistem.py: integrasi semua struktur
# ============================================================
class Sistem(SistemOrang1, SistemOrang2):
    """Menyatukan semua struktur data. Setiap struktur punya tugas jelas:
      DynamicArray -> daftar penerima, bantuan, posko, relawan
      BST          -> pencarian penerima berdasarkan ID Penerima
      HashTable    -> pencarian bantuan berdasarkan ID Bantuan
      LinkedList   -> riwayat distribusi
      Stack        -> distribusi baru yang dapat dibatalkan (undo)
      Queue        -> antrean penerima bantuan
      Graph        -> keterhubungan antarposko
    """

    def __init__(self):
        self.arr_penerima = DynamicArray()
        self.bst_penerima = BST()
        self.arr_bantuan = DynamicArray()
        self.hash_bantuan = HashTable()
        self.riwayat = LinkedList()
        self.aksi = Stack()
        self.antrean = Queue()
        self.arr_posko = DynamicArray()
        self.arr_relawan = DynamicArray()
        self.graph = Graph(berarah=False, berbobot=True)
        self._no_distribusi = 1

    # ---------- data simulasi ----------
    def muat_data_simulasi(self, n=100, seed=7):
        random.seed(seed)
        # Urutan masuk diacak: kalau ID dimasukkan urut (P001, P002, ...) ke BST,
        # tree jadi miring seperti linked list (kasus terburuk O(n)).
        data = list(generate_penerima(n))
        random.shuffle(data)
        for p in data:
            self.tambah_penerima(p)
        for b in generate_bantuan(n):
            self.tambah_bantuan(b)
        for k in generate_posko(8):
            self.arr_posko.append(k)
            self.graph.add_vertex(k.id_posko)
        for a, b, jarak in JALUR_POSKO:
            self.graph.add_edge(a, b, jarak)
        for r in generate_relawan(n // 2, self.arr_posko):
            self.arr_relawan.append(r)
        for d in generate_distribusi(n, self.arr_penerima, self.arr_bantuan):
            self.riwayat.insert_last(d)
        self._no_distribusi = n + 1

    # ---------- posko ----------
    def cari_posko(self, id_posko):
        i = self.arr_posko.cari_index(lambda k: k.id_posko == id_posko)
        return self.arr_posko.get(i) if i != -1 else None


# ============================================================
# main.py: posko, graph, menu utama
# ============================================================
# ---------------- 7. Posko & relawan ----------------
def menu_posko(s):
    while True:
        header("POSKO & RELAWAN")
        print("1. Daftar posko")
        print("2. Daftar relawan (10 pertama)")
        print("3. Relawan di satu posko")
        print("0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            tampil_n(s.arr_posko, 20)
        elif p == "2":
            tampil_n(s.arr_relawan, 10)
        elif p == "3":
            id_k = baca_teks("ID Posko (mis. K01): ").upper()
            if s.cari_posko(id_k) is None:
                print("  ! Posko tidak ditemukan.")
                continue
            n = 0
            for r in s.arr_relawan:
                if r.id_posko == id_k:
                    n += 1
                    print(f"{n}. {r}")
            print(f"Total {n} relawan.")
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------------- 8. Graph ----------------
def _variasi_graph():
    print("Contoh 4 variasi graph pada 3 simpul (A, B, C):")
    for berarah in (False, True):
        for berbobot in (False, True):
            g = Graph(berarah=berarah, berbobot=berbobot)
            for v in "ABC":
                g.add_vertex(v)
            g.add_edge("A", "B", 4)
            g.add_edge("B", "C", 7)
            print()
            g.display()


def menu_graph(s):
    while True:
        header("GRAPH ANTARPOSKO  [Adjacency List, BFS, DFS]")
        print("1. Tampilkan graph (adjacency list)")
        print("2. BFS dari posko tertentu")
        print("3. DFS dari posko tertentu")
        print("4. Penjelasan jenis graph proyek ini")
        print("5. Contoh 4 variasi graph")
        print("0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            s.graph.display()
        elif p in ("2", "3"):
            awal = (input("Posko awal (kosong = K01): ").strip().upper() or "K01")
            hasil = s.graph.bfs(awal) if p == "2" else s.graph.dfs(awal)
            if hasil is None:
                print("  ! Posko tidak ditemukan.")
                continue
            print(("BFS" if p == "2" else "DFS") + f" dari {awal}:", gabung(hasil))
        elif p == "4":
            print(f"Graph utama: {s.graph.jenis()}.")
            print("- Tidak berarah: jalan antarposko bisa dilalui dua arah.")
            print("- Berbobot: bobot = jarak antarposko (km).")
        elif p == "5":
            _variasi_graph()
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------------- main ----------------
MENU = (
    ("1", "Data Penerima", menu_penerima),
    ("2", "Data Bantuan", menu_bantuan),
    ("3", "Distribusi Bantuan", menu_distribusi),
    ("4", "Antrean Penerima", menu_antrean),
    ("5", "Cari Penerima (BST)", menu_cari_penerima),
    ("6", "Cari Bantuan (Hash Table)", menu_cari_bantuan),
    ("7", "Data Posko & Relawan", menu_posko),
    ("8", "Graph Posko (BFS/DFS)", menu_graph),
    ("9", "Pengujian Performa", menu_pengujian),
)


def main():
    s = Sistem()
    s.muat_data_simulasi(100)
    print("Data simulasi dimuat: 100 penerima, 100 bantuan, 100 distribusi, "
          "8 posko, 50 relawan.")
    while True:
        header("SISTEM PENANGGULANGAN BENCANA")
        for kode, nama, _ in MENU:
            print(f"{kode}. {nama}")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih.")
            break
        for kode, _, fungsi in MENU:
            if kode == pilihan:
                fungsi(s)
                break
        else:
            print("  ! Pilihan tidak valid.")


if __name__ == "__main__":
    main()
