class Node:
    def __init__(self, data=None, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def print_forward(self):
        if self.head is None:
            print("doubly linked list is empty...")
            return

        itr = self.head
        ll = ''

        while itr:
            ll += str(itr.data)
            if itr.next:
                ll += ' <--> '
            itr = itr.next

        print(ll)

    def print_backward(self):
        if self.head is None:
            print("doubly linked list is empty...")
            return

        # go to last node
        itr = self.head
        while itr.next:
            itr = itr.next

        ll = ''
        while itr:
            ll += str(itr.data)
            if itr.prev:
                ll += ' <--> '
            itr = itr.prev

        print(ll)


if __name__ == "__main__":

    n1 = Node(10)
    n2 = Node(20)
    n3 = Node(30)
    n4 = Node(40)

    # forward links
    n1.next = n2
    n2.next = n3
    n3.next = n4

    # backward links
    n2.prev = n1
    n3.prev = n2
    n4.prev = n3

    ll = DoublyLinkedList()
    ll.head = n1

    ll.print_forward()
    ll.print_backward()
