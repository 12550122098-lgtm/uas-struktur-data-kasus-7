from structures.linked_list import Node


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
