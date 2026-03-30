class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class SingleLinkedList:
    def __init__(self):
        self.head = None

    def print(self):
        if self.head is None:
            print(f"single linked list is empty...")
            return 
        
        itr = self.head
        ll = ''

        while True:
            ll += str(itr.data)
            itr = itr.next

            if itr == self.head:
                break
            else:
                ll += ' ---> '

        print(ll)


if __name__ == "__main__":

    n1 = Node(10)
    n2 = Node(20)
    n3 = Node(30)
    n4 = Node(40)

    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n1

    ll = SingleLinkedList()
    ll.head = n1
    ll.print()
