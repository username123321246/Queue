class Queue:
    def __init__(self, x):
        self.queue = []
        self.x = x

    def size(self):
        return len(self.queue)
    
    def enqueue(self, car):
        if self.size() < self.x:
            self.queue.append(car)

        else:
            print("The queue is full.")

    def dequeue(self):
        if self.size() == 0:
            print("The queue is empty.")

        else:
            return self.queue.pop(0)
        
    def front(self):
        if self.size() == 0:
            print("The queue is empty.")

        else:
            return self.queue[0]
        
    def rear(self):
        if self.size() == 0:
            print("The queue is full.")

        else:
            return self.queue[-1]
        
    def display(self):
        print(self.queue)

    
obj = Queue(3)
print(obj.size())
obj.display()
obj.enqueue(2)
obj.display()
obj.enqueue(14)
obj.display()
obj.enqueue(53)
obj.display()
obj.enqueue(79)
obj.display()


obj.dequeue()
obj.display()
obj.dequeue()
obj.display()
obj.dequeue()
obj.display()
obj.dequeue()
obj.display()

