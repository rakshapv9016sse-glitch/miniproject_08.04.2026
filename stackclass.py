class stack:
    def __init__(self,size):
        self.stack=[]
        self.size=size
    def push(self,value):
        if len(self.stack)==self.size:
            print("Stack overflow")
        else:
            self.stack.append(value)
            print("pushed",value)
    def pop(self):
        if len(self.stack)==0:
            print("stack underflow")
        else:
            print("popped",self.stack.pop())
    def peek(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("top:",self.stack[-1])
    def isEmpty(self):





s=stack(3)
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.display()
s.pop()
s.peek()
print("empty?",s.isEmpty())
print("full?",s.isfull())