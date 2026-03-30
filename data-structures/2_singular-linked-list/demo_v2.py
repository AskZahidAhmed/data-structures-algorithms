class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class SingleLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        nn = Node(data, None)
        
        if self.head is None:
            self.head = nn
            return
        
        itr = self.head
        while itr.next:
            itr = itr.next

        itr.next = nn

    def print(self):
        if self.head is None:
            print("Linked list is empty")
            return
        itr = self.head
        llstr = ''
        while itr:
            llstr += str(itr.data) + ' --> ' if itr.next else str(itr.data)
            itr = itr.next
        print(llstr)


if __name__ == '__main__':
    ll = SingleLinkedList()
    ll.insert_at_end(10)
    ll.insert_at_end(12)
    ll.insert_at_end(16)
    ll.print()
    
