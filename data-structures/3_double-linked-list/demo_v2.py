# _v1.py

class Node:
    def __init__(self, data=None):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        itr = self.head
        while itr.next:
            itr = itr.next

        itr.next = new_node
        new_node.prev = itr

    def print_forward(self):
        if self.head is None:
            print("doubly linked list is empty...")
            return

        itr = self.head
        ll = ""

        while itr:
            ll += str(itr.data)
            if itr.next:
                ll += " <--> "
            itr = itr.next

        print(ll)


if __name__ == "__main__":
    dll = DoublyLinkedList()

    dll.insert_at_beginning(10)
    dll.insert_at_beginning(20)
    dll.insert_at_beginning(30)
    dll.insert_at_beginning(40)

    dll.print_forward()
