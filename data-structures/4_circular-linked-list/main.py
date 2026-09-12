# circular linked list
class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None
        self.prev = None


node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5 = Node(50)

# Forward links
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = node1   # Last node points to first node

# Backward links
node2.prev = node1
node3.prev = node2
node4.prev = node3
node5.prev = node4
node1.prev = node5   # First node points back to last node

head = node1

itr = head
ll = ""

while True:
    ll += str(itr.data)

    itr = itr.next

    if itr == head:
        break

    ll += " <--> "

print(ll)

tail = head.prev
ll = ""

while True:
    ll += str(tail.data)

    tail = tail.prev

    if tail == head.prev:
        break

    ll += " <--> "

print(ll)