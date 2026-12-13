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
