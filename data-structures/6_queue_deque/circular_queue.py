class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def enqueue(self, data):
        if (self.rear + 1) % self.size == self.front:
            print(f"queue is full")
        
        if self.front == -1: 
            self.front = self.rear = 0
            self.queue[self.rear] = data
        else:
            self.rear = (self.rear + 1) % self.size
            self.queue[self.rear] = data

        print(f"{data} insrt!")

    def remove(self):
        if self.front == -1:
            print("Empty")
            return None
            
        data = self.queue[self.front]
        print(f"{data} nikal gaya!")
        
        if self.front == self.rear:    # last data nikal raha hai
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
            
        return data

    def show(self):
        if self.front == -1:
            print("Circle khali hai ☹️")
            return
            
        print("Circle mein abhi kaun kaun hai →", end=" ")
        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print()

# Let's play!
q = CircleQueue(5)

q.add("Priya")     #  Priya
q.add("Rahul")     #  Priya Rahul
q.add("Mona")      #  Priya Rahul Mona
q.add("Arjun")     #  Priya Rahul Mona Arjun
q.show()

q.remove()         # Priya nikal gaya
q.remove()         # Rahul nikal gaya
q.show()

q.add("Simran")    # circle wrap hota hai!
q.add("Chintu")
q.show()
