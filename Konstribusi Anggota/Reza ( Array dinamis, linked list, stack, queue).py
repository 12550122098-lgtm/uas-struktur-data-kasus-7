"""ORANG 1: Array, Linked List, Stack, Queue + fitur penerima & distribusi."""
from umum import *


# ============================================================
# structures/dynamic_array.py
# ============================================================
class DynamicArray:
    """Array dinamis buatan sendiri.
    Penyimpanan dasar adalah blok berukuran tetap ([None] * kapasitas).
    Saat penuh, dibuat blok baru 2x lebih besar lalu isi lama disalin (resize).
    Dipakai untuk: daftar penerima, bantuan, posko, relawan.
    """

    def __init__(self, kapasitas=4):
        if kapasitas < 1:
            kapasitas = 1
        self._kapasitas = kapasitas
        self._data = [None] * kapasitas
        self._size = 0

    def __len__(self):
        return self._size

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]

    def append(self, item):                      # O(1) amortized
        if self._size == self._kapasitas:
            self._resize(self._kapasitas * 2)
        self._data[self._size] = item
        self._size += 1

    def get(self, index):                        # O(1)
        self._cek_index(index)
        return self._data[index]

    def set(self, index, item):                  # O(1)
        self._cek_index(index)
        self._data[index] = item

    def remove_at(self, index):                  # O(n) karena elemen digeser
        self._cek_index(index)
        item = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        if self._kapasitas > 4 and self._size <= self._kapasitas // 4:
            self._resize(self._kapasitas // 2)
        return item

    def cari_index(self, kondisi):               # O(n) pencarian linear
        for i in range(self._size):
            if kondisi(self._data[i]):
                return i
        return -1

    def kapasitas(self):
        return self._kapasitas

    def _resize(self, kapasitas_baru):           # O(n)
        baru = [None] * kapasitas_baru
        for i in range(self._size):
            baru[i] = self._data[i]
        self._data = baru
        self._kapasitas = kapasitas_baru

    def _cek_index(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Indeks di luar jangkauan")

    def display(self):
        if self._size == 0:
            print("(kosong)")
        for i in range(self._size):
            print(f"[{i}] {self._data[i]}")


# ============================================================
# structures/linked_list.py
# ============================================================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list dengan pointer head dan tail.
    Dipakai untuk: riwayat distribusi bantuan.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.data
            cur = cur.next

    def insert_first(self, data):                # O(1)
        node = Node(data)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def insert_last(self, data):                 # O(1) berkat pointer tail
        node = Node(data)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def search(self, kunci, ambil_kunci=lambda d: d):   # O(n)
        cur = self.head
        while cur is not None:
            if ambil_kunci(cur.data) == kunci:
                return cur.data
            cur = cur.next
        return None

    def delete(self, kunci, ambil_kunci=lambda d: d):   # O(n)
        prev, cur = None, self.head
        while cur is not None:
            if ambil_kunci(cur.data) == kunci:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def traverse(self, maks=None):               # O(n)
        if self.head is None:
            print("(kosong)")
            return
        cur, n = self.head, 0
        while cur is not None and (maks is None or n < maks):
            print(f"{n + 1}. {cur.data}")
            cur, n = cur.next, n + 1
        if maks is not None and self.size > maks:
            print(f"... ({self.size - maks} data lainnya)")


# ============================================================
# structures/stack.py
# ============================================================
class Stack:
    """Stack (LIFO) berbasis node. Top = head.
    Dipakai untuk: riwayat distribusi yang bisa dibatalkan (undo).
    """

    def __init__(self):
        self._top = None
        self._size = 0

    def __len__(self):
        return self._size

    def __iter__(self):                          # dari top ke bawah
        cur = self._top
        while cur is not None:
            yield cur.data
            cur = cur.next

    def push(self, item):                        # O(1)
        node = Node(item)
        node.next = self._top
        self._top = node
        self._size += 1

    def pop(self):                               # O(1)
        if self.is_empty():
            raise IndexError("Stack kosong")
        node = self._top
        self._top = node.next
        self._size -= 1
        return node.data

    def peek(self):                              # O(1)
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self._top.data

    def is_empty(self):
        return self._top is None

    def display(self):
        if self.is_empty():
            print("(stack kosong)")
            return
        print("TOP")
        for item in self:
            print(f"  | {item}")
        print("BOTTOM")


# ============================================================
# structures/queue_ds.py
# ============================================================
class Queue:
    """Queue (FIFO) berbasis node dengan pointer front & rear.
    (Nama file queue_ds.py supaya tidak bentrok dengan modul bawaan 'queue'.)
    Dipakai untuk: antrean penerima bantuan.
    """

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def __len__(self):
        return self._size

    def __iter__(self):
        cur = self._front
        while cur is not None:
            yield cur.data
            cur = cur.next

    def enqueue(self, item):                     # O(1)
        node = Node(item)
        if self._rear is None:
            self._front = self._rear = node
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def dequeue(self):                           # O(1)
        if self.is_empty():
            raise IndexError("Antrean kosong")
        node = self._front
        self._front = node.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return node.data

    def front(self):                             # O(1)
        if self.is_empty():
            raise IndexError("Antrean kosong")
        return self._front.data

    def is_empty(self):
        return self._front is None

    def display(self):
        if self.is_empty():
            print("(antrean kosong)")
            return
        teks = ""
        for item in self:
            teks += (" -> " if teks else "") + str(item)
        print("DEPAN: " + teks + " :BELAKANG")


# ============================================================
# models/penerima.py
# ============================================================
class Penerima:
    """ADT Penerima/Korban. Key BST: id_penerima."""

    def __init__(self, id_penerima, nama, jumlah_keluarga, lokasi):
        self.id_penerima = id_penerima      # contoh: "P001"
        self.nama = nama                    # nama/kode simulasi
        self.jumlah_keluarga = jumlah_keluarga
        self.lokasi = lokasi                # lokasi simulasi

    def __str__(self):
        return f"{self.id_penerima} | {self.nama} | {self.jumlah_keluarga} anggota | {self.lokasi}"


# ============================================================
# models/distribusi.py
# ============================================================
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


# ============================================================
# services/sistem.py: penerima, distribusi, antrean
# ============================================================
class SistemOrang1:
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


# ============================================================
# main.py: menu penerima, distribusi, antrean
# ============================================================
# ---------------- 1. Penerima (DynamicArray + BST) ----------------
def menu_penerima(s):
    while True:
        header("DATA PENERIMA  [DynamicArray + BST]")
        print("1. Tampilkan 10 data pertama (urutan masuk, Array)")
        print("2. Tampilkan 15 data terurut ID (inorder BST)")
        print("3. Tambah penerima")
        print("4. Ubah penerima")
        print("5. Hapus penerima")
        print("6. Demo bentuk tree & traversal BST (data kecil)")
        print("0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            print(f"Total penerima: {len(s.arr_penerima)}")
            tampil_n(s.arr_penerima, 10)
        elif p == "2":
            urut = s.bst_penerima.inorder()
            for i in range(min(15, len(urut))):
                print(f"{i + 1}. {s.bst_penerima.search(urut.get(i))}")
            print(f"Total {len(urut)} | Tinggi tree: {s.bst_penerima.height()}")
        elif p == "3":
            id_p = baca_teks("ID Penerima (mis. P101): ").upper()
            nama = baca_teks("Nama/kode: ")
            jml = baca_int("Jumlah anggota keluarga: ")
            lokasi = baca_teks("Lokasi (simulasi): ")
            jalankan(lambda: (s.tambah_penerima(Penerima(id_p, nama, jml, lokasi)),
                              print("  Penerima ditambahkan.")))
        elif p == "4":
            id_p = baca_teks("ID Penerima: ").upper()
            nama = input("Nama baru (kosong = tetap): ").strip()
            jml = input("Jumlah keluarga baru (kosong = tetap): ").strip()
            lokasi = input("Lokasi baru (kosong = tetap): ").strip()
            if jml and not (jml.isdigit() and int(jml) > 0):
                print("  ! Jumlah keluarga harus angka positif.")
                continue
            jalankan(lambda: (s.ubah_penerima(id_p, nama, int(jml) if jml else None, lokasi),
                              print("  Data diubah.")))
        elif p == "5":
            id_p = baca_teks("ID Penerima: ").upper()
            jalankan(lambda: (s.hapus_penerima(id_p), print("  Penerima dihapus.")))
        elif p == "6":
            from orang2 import BST
            t = BST()
            for k in ("P050", "P030", "P070", "P020", "P040", "P060", "P080"):
                t.insert(k, k)
            print("Bentuk tree (diputar 90 derajat, root di kiri):")
            t.print_tree()
            print("Preorder  :", gabung(t.preorder()))
            print("Inorder   :", gabung(t.inorder()))
            print("Postorder :", gabung(t.postorder()))
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------------- 3. Distribusi (LinkedList + Stack) ----------------
def menu_distribusi(s):
    while True:
        header("DISTRIBUSI  [Linked List + Stack]")
        print("1. Tampilkan riwayat distribusi (10 pertama)")
        print("2. Catat distribusi baru")
        print("3. Batalkan distribusi terakhir (Stack/undo)")
        print("4. Lihat isi stack pembatalan")
        print("5. Riwayat distribusi satu penerima")
        print("0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            s.riwayat.traverse(10)
        elif p == "2":
            id_p = baca_teks("ID Penerima: ").upper()
            id_b = baca_teks("ID Bantuan: ").upper()
            tgl = baca_tanggal("Tanggal (YYYY-MM-DD, kosong = hari ini): ")
            jalankan(lambda: print("  Tercatat:", s.catat_distribusi(id_p, id_b, tgl)))
        elif p == "3":
            jalankan(lambda: print("  Dibatalkan:", s.batalkan_distribusi_terakhir()))
        elif p == "4":
            s.aksi.display()
        elif p == "5":
            id_p = baca_teks("ID Penerima: ").upper()
            n = 0
            for d in s.riwayat:
                if d.id_penerima == id_p:
                    n += 1
                    print(f"{n}. {d}")
            if n == 0:
                print("(tidak ada riwayat)")
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------------- 4. Antrean (Queue) ----------------
def menu_antrean(s):
    while True:
        header("ANTREAN PENERIMA  [Queue]")
        print("1. Masukkan penerima ke antrean")
        print("2. Lihat antrean")
        print("3. Panggil penerima berikutnya (dequeue)")
        print("0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            id_p = baca_teks("ID Penerima: ").upper()
            jalankan(lambda: (s.masuk_antrean(id_p), print("  Masuk antrean.")))
        elif p == "2":
            print(f"Panjang antrean: {len(s.antrean)}")
            s.antrean.display()
        elif p == "3":
            try:
                pen = s.panggil_berikutnya()
            except ValueError as e:
                print(f"  ! {e}")
                continue
            print("  Dipanggil:", pen)
            if input("Langsung catat distribusi? (y/n): ").strip().lower() == "y":
                id_b = baca_teks("ID Bantuan: ").upper()
                tgl = baca_tanggal("Tanggal (kosong = hari ini): ")
                jalankan(lambda: print("  Tercatat:",
                                       s.catat_distribusi(pen.id_penerima, id_b, tgl)))
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")
