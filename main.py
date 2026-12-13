"""Sistem Manajemen Penanggulangan Bencana dan Distribusi Bantuan (CLI)."""
from datetime import date

from models.penerima import Penerima
from models.bantuan import Bantuan
from services.sistem import Sistem
from structures.bst import BST
from structures.hash_table import HashTable
from structures.graph import Graph
import benchmark


# ---------------- helper input & tampilan ----------------
def baca_teks(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("  ! Input tidak boleh kosong.")


def baca_int(prompt, minimum=1):
    while True:
        s = input(prompt).strip()
        if s.lstrip("-").isdigit() and int(s) >= minimum:
            return int(s)
        print(f"  ! Masukkan angka bulat >= {minimum}.")


def baca_tanggal(prompt):
    while True:
        s = input(prompt).strip()
        if s == "":
            return date.today().isoformat()
        bagian = s.split("-")
        if (len(bagian) == 3 and len(bagian[0]) == 4 and
                all(b.isdigit() for b in bagian) and
                1 <= int(bagian[1]) <= 12 and 1 <= int(bagian[2]) <= 31):
            return s
        print("  ! Format tanggal YYYY-MM-DD (kosongkan = hari ini).")


def gabung(arr, pemisah=" -> "):
    teks = ""
    for x in arr:
        teks += (pemisah if teks else "") + str(x)
    return teks


def tampil_n(arr, n=10):
    total = len(arr)
    for i in range(min(n, total)):
        print(f"{i + 1}. {arr.get(i)}")
    if total > n:
        print(f"... ({total - n} data lainnya, total {total})")
    elif total == 0:
        print("(kosong)")


def jalankan(aksi):
    """Jalankan aksi; pesan error validasi ditampilkan, program tidak crash."""
    try:
        aksi()
    except ValueError as e:
        print(f"  ! {e}")


def header(judul):
    print("\n" + "=" * 46)
    print(f" {judul}")
    print("=" * 46)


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


# ---------------- 9. Pengujian ----------------
def menu_pengujian(s):
    header("PENGUJIAN PERFORMA")
    print("Mengukur insert/search/delete pada N = 100, 1.000, 10.000 ...")
    benchmark.jalankan_benchmark()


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
