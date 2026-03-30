class Queue:
    def __init__(self):
        self.items = []

    def insert_at_end(self, data):
        self.items.append(data)

    def delete_at_front(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items.pop(0)

    def insert_at_front(self, data):
        self.items.insert(0, data)

    def delete_at_end(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return "Queue is empty"
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)
    
    def __str__(self):
        return f"Queue({self.items})"
        

q = Queue()
q.insert_at_end(10)
q.insert_at_front(20)
q.insert_at_end(30)
q.insert_at_end(40)
q.insert_at_front(50)

print(q.delete_at_end())
print(q.delete_at_end())
print(q.delete_at_end())
print(q.delete_at_front())
print(q.delete_at_front())
print(q.delete_at_end())
print(q.delete_at_end())





