
class Stack:
    def __init__(self):
        self.size = 5
        self.stack = [0] * self.size
        self.top = -1

    def push(self):
        if self.top == self.size - 1:
            print("Stack Overflow!")
        else:
            n = int(input("Enter element: "))
            self.top += 1
            self.stack[self.top] = n
            print("Element inserted successfully")

    def pop(self):
        if self.top == -1:
            print("Stack Underflow!")
        else:
            print("Deleted element:", self.stack[self.top])
            self.top -= 1

    def peek(self):
        if self.top == -1:
            print("Stack is Empty!")
        else:
            print("Top element:", self.stack[self.top])

    def display(self):
        if self.top == -1:
            print("Stack is Empty!")
        else:
            print("Stack elements:")
            for i in range(self.top, -1, -1):
                print(self.stack[i])


s = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        s.push()
    elif ch == 2:
        s.pop()
    elif ch == 3:
        s.peek()
    elif ch == 4:
        s.display()
    elif ch == 5:
        print("Program Exit")
        break
    else:
        print("Invalid Choice!")
