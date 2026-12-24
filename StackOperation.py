class Stack:
    def __inif__(self):
        self.items=[]

    def push(self,x):
        self.items.append(x)

    def pop(self):
        if len(self.item)==0:
            print("Stack is Empty")
        else:
            print("Deleted",self.items.pop())

    def peek(self):
        print("Top is",self.items[len(self.items)-1])

    def show(self):
        print("stack",self.items)

st=Stack()
st.push(10)
st.push(20)
st.push(30)
st.push(40)
st.push(50)
st.show()
st.peek()
st.pop()
st.pop()
st.show()
    
