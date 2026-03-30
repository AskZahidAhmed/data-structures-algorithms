class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        self.prev = None


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def get_length(self):
        if self.is_empty():
            return 0
        count = 1
        itr = self.head.next
        while itr != self.head:
            count += 1
            itr = itr.next
        return count

    def print(self):
        if self.is_empty():
            print("Circular Doubly Linked List is empty")
            return

        itr = self.head
        start = self.head
        llstr = ''

        while True:
            llstr += str(itr.data) + " ↔ "
            itr = itr.next
            if itr == start:
                break

        print(llstr.rstrip(" ↔ ") + f"  ↺ (back to {self.head.data})")

    def insert_at_beginning(self, data):
        node = Node(data)
        if self.is_empty():
            self.head = node
            node.next = node
            node.prev = node
            return

        node.next = self.head
        node.prev = self.head.prev
        self.head.prev.next = node
        self.head.prev = node
        self.head = node

    def insert_at_end(self, data):
        node = Node(data)
        if self.is_empty():
            self.head = node
            node.next = node
            node.prev = node
            return

        node.next = self.head
        node.prev = self.head.prev
        self.head.prev.next = node
        self.head.prev = node

    def insert_at(self, index, data):
        if index < 0 or index > self.get_length():
            raise IndexError("Index out of range")

        if index == 0:
            self.insert_at_beginning(data)
            return

        if index == self.get_length():
            self.insert_at_end(data)
            return

        # Find node at position index-1
        count = 0
        itr = self.head
        while count < index - 1:
            itr = itr.next
            count += 1

        node = Node(data)
        node.next = itr.next
        node.prev = itr
        itr.next.prev = node
        itr.next = node

    def remove_at(self, index):
        if self.is_empty():
            raise IndexError("List is empty")

        length = self.get_length()
        if index < 0 or index >= length:
            raise IndexError("Index out of range")

        if length == 1:
            self.head = None
            return

        # Special case: remove head (index 0)
        if index == 0:
            self.head.prev.next = self.head.next
            self.head.next.prev = self.head.prev
            self.head = self.head.next
            return

        # Find node to remove
        count = 0
        itr = self.head
        while count < index:
            itr = itr.next
            count += 1

        # Remove itr
        itr.prev.next = itr.next
        itr.next.prev = itr.prev

    def insert_after_value(self, data_after, data_to_insert):
        if self.is_empty():
            return

        itr = self.head
        start = self.head
        while True:
            if itr.data == data_after:
                node = Node(data_to_insert)
                node.next = itr.next
                node.prev = itr
                itr.next.prev = node
                itr.next = node
                return
            itr = itr.next
            if itr == start:
                break
        # Value not found → you can raise exception or just do nothing

    def remove_by_value(self, data):
        if self.is_empty():
            return

        itr = self.head
        start = self.head
        while True:
            if itr.data == data:
                if itr.next == itr:  # only one node
                    self.head = None
                    return

                itr.prev.next = itr.next
                itr.next.prev = itr.prev

                if itr == self.head:
                    self.head = itr.next

                return

            itr = itr.next
            if itr == start:
                break
        # Value not found → do nothing or raise exception

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)


# ────────────────────────────────────────────────
if __name__ == '__main__':
    cdll = CircularDoublyLinkedList()

    cdll.insert_values(["banana", "mango", "grapes", "orange"])
    print("Initial:")
    cdll.print()

    print("\nInsert apple after mango:")
    cdll.insert_after_value("mango", "apple")
    cdll.print()

    print("\nInsert kiwi at index 2:")
    cdll.insert_at(2, "kiwi")
    cdll.print()

    print("\nRemove at index 1 (mango):")
    cdll.remove_at(1)
    cdll.print()

    print("\nRemove at index 0 (banana):")
    cdll.remove_at(0)
    cdll.print()

    print("\nRemove orange by value:")
    cdll.remove_by_value("orange")
    cdll.print()