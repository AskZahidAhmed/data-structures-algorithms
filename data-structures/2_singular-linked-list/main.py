class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)
n5 = Node(50)

head = n1
n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5

ll = ""
itr = head
while itr:
    ll += str(itr.data)
    if itr.next:
        ll += " -->> "
    itr = itr.next
print(ll)

    