# Sistem Manajemen Penanggulangan Bencana dan Distribusi Bantuan

UAS Struktur Data (PIF251315) - Kelompok 7 - Kasus 7
UIN Sultan Syarif Kasim Riau

## Deskripsi
Aplikasi CLI untuk mengelola data penerima bantuan, bantuan, distribusi, relawan,
dan posko. Seluruh struktur data dibuat sendiri (tanpa library bawaan sebagai
pengganti inti). Semua data bersifat simulasi.

## Anggota Kelompok
- (Reza Rafki Alkhairi / 12550112256)
- (Adya Meka Putri / 12550122098)
- (Alinda Zahra / 12550121875)

## Kebutuhan
- Python 3.8+ (hanya library standar)

## Cara Menjalankan
```
python main.py
python benchmark.py     # pengukuran waktu saja
```

## Pemetaan Struktur Data
| Kebutuhan | Struktur Data | File |
|---|---|---|
| Daftar penerima, bantuan, posko, relawan | DynamicArray | structures/dynamic_array.py |
| Riwayat distribusi | Linked List | structures/linked_list.py |
| Pembatalan distribusi (undo) | Stack | structures/stack.py |
| Antrean penerima | Queue | structures/queue_ds.py |
| Cari penerima berdasarkan ID | BST | structures/bst.py |
| Cari bantuan berdasarkan ID | Hash Table (chaining) | structures/hash_table.py |
| Keterhubungan antarposko (BFS/DFS) | Graph (adjacency list) | structures/graph.py |

## Struktur Proyek
```
main.py            menu CLI
benchmark.py       pengukuran waktu & tabel Big-O
models/            kelas data (Penerima, Bantuan, Distribusi, Relawan, Posko)
structures/        struktur data buatan sendiri
services/sistem.py integrasi semua struktur data
data/generator.py  generator data simulasi (100+ record)
docs/              laporan & screenshot
```

## Graph
Graph utama: **tidak berarah dan berbobot** (bobot = jarak antarposko dalam km).
Menu 8 -> opsi 5 menampilkan contoh keempat variasi graph.
