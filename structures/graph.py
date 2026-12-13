from structures.dynamic_array import DynamicArray
from structures.linked_list import LinkedList
from structures.queue_ds import Queue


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
