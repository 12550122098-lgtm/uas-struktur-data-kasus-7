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
