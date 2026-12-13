from structures.linked_list import Node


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
