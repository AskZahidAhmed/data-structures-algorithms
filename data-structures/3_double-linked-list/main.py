# doubly linked list
class Node:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5 = Node(50)

head = node1

# Forward links
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

# Backward links
node2.prev = node1
node3.prev = node2
node4.prev = node3
node5.prev = node4

# Traverse forward
itr = head
ll = ""
while itr:
    ll += str(itr.data)
    if itr.next:
        ll += " <--> "
    itr = itr.next
print(ll)

#  Traverse Backward
tail = node5
ll = ""
while tail:
    ll += str(tail.data)
    if tail.prev:
        ll += " <--> "
    tail = tail.prev
print(ll)
