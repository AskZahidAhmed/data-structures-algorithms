class Stack:
    def __init__(self):
        self.s = []

    def push(self, data):
        self.s.append(data)

    def pop(self):
        if not self.is_empty():
            return self.s.pop()
        else:
            raise Exception("Stack is empty")
            return None

    def peek(self):
        if not self.is_empty():
            return self.s[-1]
        else:
            raise Exception("Stack is empty")

    def is_empty(self):
        return len(self.s) == 0

    def size(self):
        return len(self.s)
        

stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)

print(stack.peek())  # Output: 30
print(stack.pop())   # Output: 30
print(stack.size())  # Output: 2
