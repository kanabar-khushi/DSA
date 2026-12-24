class Queue:
    def __inif__(self):
        self.items=[]

    def enqueue(self,x):
        self.items.append(x)

    def dequeue(self):
        if len(self.item)==0:
            print("Queue is Empty")
        else:
            print("Deleted",self.items.pop())

    def front(self):
        print("front is",self.items[0])

    def show(self):
        print("Queue",self.items)

    q=Queue()
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    q.enqueue(40)
    q.enqueue(50)
    q.show()
    q.front()
    q.dequeue()
    q.dequeue()
    q.show()
    
