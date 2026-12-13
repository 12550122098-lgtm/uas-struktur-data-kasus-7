"""Pengukuran waktu insert / search / delete (rata-rata mikrodetik per operasi)."""
import time
import random
from structures.dynamic_array import DynamicArray
from structures.linked_list import LinkedList
from structures.bst import BST
from structures.hash_table import HashTable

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


if __name__ == "__main__":
    jalankan_benchmark()
