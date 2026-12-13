import random
from models.distribusi import Distribusi
from structures.dynamic_array import DynamicArray
from structures.linked_list import LinkedList
from structures.stack import Stack
from structures.queue_ds import Queue
from structures.bst import BST
from structures.hash_table import HashTable
from structures.graph import Graph
from data import generator


class Sistem:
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
        data = list(generator.generate_penerima(n))
        random.shuffle(data)
        for p in data:
            self.tambah_penerima(p)
        for b in generator.generate_bantuan(n):
            self.tambah_bantuan(b)
        for k in generator.generate_posko(8):
            self.arr_posko.append(k)
            self.graph.add_vertex(k.id_posko)
        for a, b, jarak in generator.JALUR_POSKO:
            self.graph.add_edge(a, b, jarak)
        for r in generator.generate_relawan(n // 2, self.arr_posko):
            self.arr_relawan.append(r)
        for d in generator.generate_distribusi(n, self.arr_penerima, self.arr_bantuan):
            self.riwayat.insert_last(d)
        self._no_distribusi = n + 1

    # ---------- penerima (DynamicArray + BST) ----------
    def tambah_penerima(self, p):
        if self.bst_penerima.search(p.id_penerima) is not None:
            raise ValueError("ID penerima sudah dipakai.")
        self.arr_penerima.append(p)
        self.bst_penerima.insert(p.id_penerima, p)

    def ubah_penerima(self, id_penerima, nama=None, jumlah_keluarga=None, lokasi=None):
        p = self.bst_penerima.search(id_penerima)
        if p is None:
            raise ValueError("Penerima tidak ditemukan.")
        if nama:
            p.nama = nama
        if jumlah_keluarga:
            p.jumlah_keluarga = jumlah_keluarga
        if lokasi:
            p.lokasi = lokasi
        idx = self.arr_penerima.cari_index(lambda x: x.id_penerima == id_penerima)
        self.arr_penerima.set(idx, p)

    def hapus_penerima(self, id_penerima):
        if not self.bst_penerima.delete(id_penerima):
            raise ValueError("Penerima tidak ditemukan.")
        idx = self.arr_penerima.cari_index(lambda x: x.id_penerima == id_penerima)
        self.arr_penerima.remove_at(idx)

    # ---------- bantuan (DynamicArray + HashTable) ----------
    def tambah_bantuan(self, b):
        if self.hash_bantuan.search(b.id_bantuan) is not None:
            raise ValueError("ID bantuan sudah dipakai.")
        self.arr_bantuan.append(b)
        self.hash_bantuan.insert(b.id_bantuan, b)

    def hapus_bantuan(self, id_bantuan):
        if not self.hash_bantuan.delete(id_bantuan):
            raise ValueError("Bantuan tidak ditemukan.")
        idx = self.arr_bantuan.cari_index(lambda x: x.id_bantuan == id_bantuan)
        self.arr_bantuan.remove_at(idx)

    # ---------- distribusi (LinkedList + Stack) ----------
    def catat_distribusi(self, id_penerima, id_bantuan, tanggal):
        if self.bst_penerima.search(id_penerima) is None:
            raise ValueError("ID penerima tidak ditemukan.")
        if self.hash_bantuan.search(id_bantuan) is None:
            raise ValueError("ID bantuan tidak ditemukan.")
        d = Distribusi(f"D{self._no_distribusi:03d}", id_penerima, id_bantuan, tanggal)
        self._no_distribusi += 1
        self.riwayat.insert_last(d)
        self.aksi.push(d)
        return d

    def batalkan_distribusi_terakhir(self):
        if self.aksi.is_empty():
            raise ValueError("Tidak ada distribusi baru yang bisa dibatalkan.")
        d = self.aksi.pop()
        d.status = "Dibatalkan"
        return d

    # ---------- antrean (Queue) ----------
    def masuk_antrean(self, id_penerima):
        if self.bst_penerima.search(id_penerima) is None:
            raise ValueError("ID penerima tidak ditemukan.")
        for x in self.antrean:
            if x == id_penerima:
                raise ValueError("Penerima sudah ada di antrean.")
        self.antrean.enqueue(id_penerima)

    def panggil_berikutnya(self):
        if self.antrean.is_empty():
            raise ValueError("Antrean kosong.")
        return self.bst_penerima.search(self.antrean.dequeue())

    # ---------- posko ----------
    def cari_posko(self, id_posko):
        i = self.arr_posko.cari_index(lambda k: k.id_posko == id_posko)
        return self.arr_posko.get(i) if i != -1 else None
