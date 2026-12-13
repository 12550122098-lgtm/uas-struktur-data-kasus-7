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
