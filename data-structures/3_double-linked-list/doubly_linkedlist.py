class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def print_forward(self):
        if self.head is None:
            print("Doubly Linked List is empty")
            return

        itr = self.head
        llstr = ''
        while itr:
            llstr += str(itr.data) + " <--> "
            itr = itr.next
        print(llstr.rstrip(" <-->"))

    def print_backward(self):
        if self.head is None:
            print("Doubly Linked List is empty")
            return

        # Go to tail
        itr = self.head
        while itr.next:
            itr = itr.next

        # Print from tail to head
        llstr = ''
        while itr:
            llstr += str(itr.data) + " <--> "
            itr = itr.prev
        print(llstr.rstrip(" <-->"))

    def get_length(self):
        count = 0
        itr = self.head
        while itr:
            count += 1
            itr = itr.next
        return count

    def insert_at_end(self, data):
        nn = Node(data)
        if self.head is None:
            self.head = nn
            return

        itr = self.head
        while itr.next:
            itr = itr.next

        itr.next = nn
        nn.prev = itr
        
    def insert_at_beginning(self, data):
        nn = Node(data)
        if self.head is None:
            self.head = nn
            return
        
        nn.next = self.head
        if self.head:
            self.head.prev = nn
        self.head = nn


    def insert_at(self, index, data):
        if index < 0 or index > self.get_length():
            raise Exception("Invalid Index")

        if index == 0:
            self.insert_at_beginning(data)
            return

        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                node = Node(data)
                node.next = itr.next
                node.prev = itr
                if itr.next:
                    itr.next.prev = node
                itr.next = node
                break
            itr = itr.next
            count += 1

    def remove_at(self, index):
        if index < 0 or index >= self.get_length():
            raise Exception("Invalid Index")

        if index == 0:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            return

        count = 0
        itr = self.head
        while itr:
            if count == index:
                itr.prev.next = itr.next
                if itr.next:
                    itr.next.prev = itr.prev
                break
            itr = itr.next
            count += 1

    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    def insert_after_value(self, data_after, data_to_insert):
        if self.head is None:
            return

        itr = self.head
        while itr:
            if itr.data == data_after:
                node = Node(data_to_insert)
                node.next = itr.next
                node.prev = itr
                if itr.next:
                    itr.next.prev = node
                itr.next = node
                return
            itr = itr.next

    def remove_by_value(self, data):
        if self.head is None:
            return

        itr = self.head
        while itr:
            if itr.data == data:
                # If head
                if itr == self.head:
                    self.head = itr.next
                    if self.head:
                        self.head.prev = None
                else:
                    itr.prev.next = itr.next
                    if itr.next:
                        itr.next.prev = itr.prev
                return
            itr = itr.next


if __name__ == '__main__':
    dll = DoublyLinkedList()
    dll.insert_values(["banana", "mango", "grapes", "orange"])
    print("Forward : ", end="")
    dll.print_forward()

    dll.insert_after_value("mango", "apple")
    print("After insert apple after mango : ", end="")
    dll.print_forward()

    dll.remove_by_value("orange")
    print("After remove orange : ", end="")
    dll.print_forward()

    dll.remove_by_value("figs")  # doesn't exist → no change
    print("After trying to remove figs : ", end="")
    dll.print_forward()

    print("\nBackward traversal:")
    dll.print_backward()