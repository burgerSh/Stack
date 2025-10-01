class Stack:
    def __init__(self):
        self.array = []

    def push(self, item):
        self.array.append(item)

    def pop(self):
        if not self.is_empty():
            return self.array.pop()
        else:
            return "Stack is empty!"

    def peek(self):

        if not self.is_empty():
            return self.array[-1]
        else:

            return "Stack is empty!"

    def is_empty(self):
        return len(self.array) == 0

    def size(self):
        return len(self.array)



s = Stack()
for  i in range(1, 6):
    s.push(i)

print("Is empty? ", s.is_empty()) 
print("Size after push:", s.size()) 
print("Top element:", s.peek())    


print("Pop:", s.pop()) 
print("Pop:", s.pop()) 
print("Pop:", s.pop()) 
print("Pop:", s.pop()) 
print("Pop:", s.pop()) 


print("Is empty? ", s.is_empty()) 
print("Pop from empty:", s.pop()) 