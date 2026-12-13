"""ORANG 2: BST, Hash Table + pengujian & analisis Big-O."""
import time
import random
from umum import *
from orang1 import DynamicArray, LinkedList


# ============================================================
# structures/bst.py
# ============================================================
class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class BST:
    """Binary Search Tree, key = id_penerima.
    insert/search/delete dibuat iteratif supaya aman untuk tree miring
    (tidak kena batas rekursi Python). Traversal memakai rekursi.
    """

    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key, data):                 # rata-rata O(log n), terburuk O(n)
        node = BSTNode(key, data)
        if self.root is None:
            self.root = node
            self.size += 1
            return True
        cur = self.root
        while True:
            if key == cur.key:
                return False                     # duplikat ditolak
            if key < cur.key:
                if cur.left is None:
                    cur.left = node
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    break
                cur = cur.right
        self.size += 1
        return True

    def search(self, key):                       # rata-rata O(log n), terburuk O(n)
        cur = self.root
        while cur is not None:
            if key == cur.key:
                return cur.data
            cur = cur.left if key < cur.key else cur.right
        return None

    def jalur(self, key):
        """Kunci-kunci yang dikunjungi saat mencari key (untuk demo)."""
        hasil = DynamicArray()
        cur = self.root
        while cur is not None:
            hasil.append(cur.key)
            if key == cur.key:
                break
            cur = cur.left if key < cur.key else cur.right
        return hasil

    def delete(self, key):                       # rata-rata O(log n), terburuk O(n)
        parent, cur = None, self.root
        while cur is not None and cur.key != key:
            parent = cur
            cur = cur.left if key < cur.key else cur.right
        if cur is None:
            return False
        if cur.left is not None and cur.right is not None:
            # 2 anak: ganti dengan successor (terkecil di subtree kanan)
            sp, s = cur, cur.right
            while s.left is not None:
                sp, s = s, s.left
            cur.key, cur.data = s.key, s.data
            parent, cur = sp, s                  # sekarang hapus s (maks 1 anak)
        anak = cur.left if cur.left is not None else cur.right   # leaf / 1 anak
        if parent is None:
            self.root = anak
        elif parent.left is cur:
            parent.left = anak
        else:
            parent.right = anak
        self.size -= 1
        return True

    def preorder(self):                          # Root - Kiri - Kanan
        hasil = DynamicArray()
        self._pre(self.root, hasil)
        return hasil

    def inorder(self):                           # Kiri - Root - Kanan (urut)
        hasil = DynamicArray()
        self._in(self.root, hasil)
        return hasil

    def postorder(self):                         # Kiri - Kanan - Root
        hasil = DynamicArray()
        self._post(self.root, hasil)
        return hasil

    def _pre(self, n, hasil):
        if n is not None:
            hasil.append(n.key)
            self._pre(n.left, hasil)
            self._pre(n.right, hasil)

    def _in(self, n, hasil):
        if n is not None:
            self._in(n.left, hasil)   
            hasil.append(n.key)
            self._in(n.right, hasil)

    def _post(self, n, hasil):
        if n is not None:
            self._post(n.left, hasil)
            self._post(n.right, hasil)
            hasil.append(n.key)

    def height(self):
        return self._tinggi(self.root)

    def _tinggi(self, n):
        if n is None:
            return 0
        return 1 + max(self._tinggi(n.left), self._tinggi(n.right))

    def print_tree(self):
        """Cetak tree diputar 90 derajat: kanan di atas, kiri di bawah,
        root di paling kiri."""
        if self.root is None:
            print("(tree kosong)")
            return
        self._cetak(self.root, 0)

    def _cetak(self, n, level):
        if n is None:
            return
        self._cetak(n.right, level + 1)
        print("     " * level + str(n.key))
        self._cetak(n.left, level + 1)


# ============================================================
# structures/hash_table.py
# ============================================================
class _Entry:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    """Hash Table buatan sendiri, collision handling = separate chaining.
    Key = id_bantuan. Resize (kapasitas 2x+1) saat load factor > 0.7.
    """

    BATAS_LOAD_FACTOR = 0.7

    def __init__(self, kapasitas=11, auto_resize=True):
        self._kapasitas = kapasitas
        self._buckets = [None] * kapasitas
        self.size = 0
        self.auto_resize = auto_resize
        self.jumlah_collision = 0
        self.jumlah_resize = 0

    def __len__(self):
        return self.size

    def kapasitas(self):
        return self._kapasitas

    def _hash(self, key):
        """Polynomial rolling hash: h = h*31 + kode karakter, lalu modulo kapasitas."""
        h = 0
        for ch in str(key):
            h = (h * 31 + ord(ch)) % 1000000007
        return h % self._kapasitas

    def index_untuk(self, key):
        return self._hash(key)

    def insert(self, key, value):                # rata-rata O(1)
        idx = self._hash(key)
        cur = self._buckets[idx]
        while cur is not None:
            if cur.key == key:
                cur.value = value                # key sudah ada -> update
                return False
            cur = cur.next
        entry = _Entry(key, value)
        if self._buckets[idx] is not None:
            self.jumlah_collision += 1           # bucket sudah terisi -> collision
        entry.next = self._buckets[idx]
        self._buckets[idx] = entry
        self.size += 1
        if self.auto_resize and self.load_factor() > self.BATAS_LOAD_FACTOR:
            self._resize()
        return True

    def search(self, key):                       # rata-rata O(1), terburuk O(n)
        cur = self._buckets[self._hash(key)]
        while cur is not None:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def delete(self, key):                       # rata-rata O(1)
        idx = self._hash(key)
        prev, cur = None, self._buckets[idx]
        while cur is not None:
            if cur.key == key:
                if prev is None:
                    self._buckets[idx] = cur.next
                else:
                    prev.next = cur.next
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def load_factor(self):
        return self.size / self._kapasitas

    def _resize(self):                           # O(n): semua data di-hash ulang
        lama = self._buckets
        self._kapasitas = 2 * self._kapasitas + 1
        self._buckets = [None] * self._kapasitas
        for head in lama:
            e = head
            while e is not None:
                nxt = e.next
                idx = self._hash(e.key)
                e.next = self._buckets[idx]
                self._buckets[idx] = e
                e = nxt
        self.jumlah_resize += 1

    def display(self, tampilkan_kosong=False, maks_bucket=None):
        print(f"Kapasitas: {self._kapasitas} | Data: {self.size} | "
              f"Load factor: {self.load_factor():.2f} | "
              f"Collision: {self.jumlah_collision} | Resize: {self.jumlah_resize}")
        tampil = 0
        for i in range(self._kapasitas):
            head = self._buckets[i]
            if head is None and not tampilkan_kosong:
                continue
            if maks_bucket is not None and tampil >= maks_bucket:
                print("...")
                break
            rantai, e = "", head
            while e is not None:
                rantai += (" -> " if rantai else "") + str(e.key)
                e = e.next
            print(f"[{i:>3}] {rantai if rantai else '(kosong)'}")
            tampil += 1


# ============================================================
# models/bantuan.py
# ============================================================
class Bantuan:
    """ADT Bantuan. Key Hash Table: id_bantuan."""

    def __init__(self, id_bantuan, jenis, jumlah, satuan):
        self.id_bantuan = id_bantuan        # contoh: "B001"
        self.jenis = jenis                  # beras, selimut, obat, ...
        self.jumlah = jumlah
        self.satuan = satuan                # kg, pcs, dus, ...

    def __str__(self):
        return f"{self.id_bantuan} | {self.jenis} | {self.jumlah} {self.satuan}"


# ============================================================
# benchmark.py
# ============================================================
UKURAN = [100, 1000, 10000]
SAMPEL = 100          # jumlah key yang dicari/dihapus pada tiap ukuran

TEORI = [
    ("DynamicArray", "O(1) amortized", "O(n)", "O(n)"),
    ("Linked List", "O(1) di tail", "O(n)", "O(n)"),
    ("BST (acak)", "O(log n)", "O(log n)", "O(log n)"),
    ("BST (terurut/miring)", "O(n)", "O(n)", "O(n)"),
    ("Hash Table", "O(1) rata-rata", "O(1) rata-rata", "O(1) rata-rata"),
]


def _rata(fungsi, kunci):
    mulai = time.perf_counter()
    for k in kunci:
        fungsi(k)
    return (time.perf_counter() - mulai) / len(kunci) * 1_000_000


def _kunci_acak(n):
    angka = random.sample(range(1, n * 10), n)
    return [f"P{a:06d}" for a in angka]


def _ukur(nama, n, kunci, insert, search, delete):
    t_ins = _rata(insert, kunci)
    sampel = random.sample(kunci, min(SAMPEL, n))
    t_cari = _rata(search, sampel)
    t_hapus = _rata(delete, sampel)
    print(f"{nama:<22}{n:>8}{t_ins:>16.2f}{t_cari:>16.2f}{t_hapus:>16.2f}")


def jalankan_benchmark():
    random.seed(1)
    print(f"{'Struktur':<22}{'N':>8}{'Insert (us)':>16}{'Search (us)':>16}{'Delete (us)':>16}")
    print("-" * 78)
    for n in UKURAN:
        kunci = _kunci_acak(n)

        arr = DynamicArray()
        cari = lambda k: arr.cari_index(lambda x: x == k)
        _ukur("DynamicArray", n, kunci, arr.append, cari,
              lambda k: arr.remove_at(cari(k)))

        ll = LinkedList()
        _ukur("Linked List", n, kunci, ll.insert_last, ll.search, ll.delete)

        bst = BST()
        _ukur("BST (acak)", n, kunci, lambda k: bst.insert(k, k), bst.search, bst.delete)

        urut = sorted(kunci)
        bst2 = BST()
        _ukur("BST (terurut/miring)", n, urut, lambda k: bst2.insert(k, k),
              bst2.search, bst2.delete)

        ht = HashTable()
        _ukur("Hash Table", n, kunci, lambda k: ht.insert(k, k), ht.search, ht.delete)
        print()

    print("Teori Big-O:")
    print(f"{'Struktur':<22}{'Insert':>18}{'Search':>18}{'Delete':>18}")
    for baris in TEORI:
        print(f"{baris[0]:<22}{baris[1]:>18}{baris[2]:>18}{baris[3]:>18}")


# ============================================================
# services/sistem.py: bantuan
# ============================================================
class SistemOrang2:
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


# ============================================================
# main.py: menu bantuan, pencarian, pengujian
# ============================================================
# ---------------- 2. Bantuan (DynamicArray + HashTable) ----------------
def menu_bantuan(s):
    while True:
        header("DATA BANTUAN  [DynamicArray + Hash Table]")
        print("1. Tampilkan 10 data pertama")
        print("2. Tambah bantuan")
        print("3. Hapus bantuan")
        print("4. Lihat kondisi Hash Table (load factor, resize)")
        print("5. Demo collision & resizing")
        print("0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            print(f"Total bantuan: {len(s.arr_bantuan)}")
            tampil_n(s.arr_bantuan, 10)
        elif p == "2":
            id_b = baca_teks("ID Bantuan (mis. B101): ").upper()
            jenis = baca_teks("Jenis: ")
            jml = baca_int("Jumlah: ")
            satuan = baca_teks("Satuan: ")
            jalankan(lambda: (s.tambah_bantuan(Bantuan(id_b, jenis, jml, satuan)),
                              print("  Bantuan ditambahkan.")))
        elif p == "3":
            id_b = baca_teks("ID Bantuan: ").upper()
            jalankan(lambda: (s.hapus_bantuan(id_b), print("  Bantuan dihapus.")))
        elif p == "4":
            s.hash_bantuan.display(maks_bucket=15)
        elif p == "5":
            print("-- Tabel kecil (kapasitas 3), resize dimatikan --")
            h = HashTable(3, auto_resize=False)
            for k in ("B001", "B002", "B003", "B004"):
                h.insert(k, k)
                print(f"insert {k} -> bucket {h.index_untuk(k)}")
            h.display(tampilkan_kosong=True)
            print("Ada collision: dua key masuk bucket yang sama (disimpan berantai).")
            print("\n-- Tabel yang sama, resize dihidupkan (batas load factor 0.7) --")
            h2 = HashTable(3, auto_resize=True)
            for k in ("B001", "B002", "B003", "B004"):
                h2.insert(k, k)
            h2.display(tampilkan_kosong=True)
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------------- 5. Cari penerima (BST) ----------------
def menu_cari_penerima(s):
    header("CARI PENERIMA  [BST]")
    id_p = baca_teks("ID Penerima: ").upper()
    hasil = s.bst_penerima.search(id_p)
    print("Jalur pencarian di tree:", gabung(s.bst_penerima.jalur(id_p)))
    print("Hasil:", hasil if hasil else "tidak ditemukan")


# ---------------- 6. Cari bantuan (Hash Table) ----------------
def menu_cari_bantuan(s):
    header("CARI BANTUAN  [Hash Table]")
    id_b = baca_teks("ID Bantuan: ").upper()
    print(f"Fungsi hash mengarahkan '{id_b}' ke bucket {s.hash_bantuan.index_untuk(id_b)}")
    hasil = s.hash_bantuan.search(id_b)
    print("Hasil:", hasil if hasil else "tidak ditemukan")


# ---------------- 9. Pengujian ----------------
def menu_pengujian(s):
    header("PENGUJIAN PERFORMA")
    print("Mengukur insert/search/delete pada N = 100, 1.000, 10.000 ...")
    jalankan_benchmark()
