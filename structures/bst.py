from structures.dynamic_array import DynamicArray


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
