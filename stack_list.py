#stack implement as a python list 
class Arraystack:
    def __init__(self,stack,item,name):
      self.stack = stack
      self.item = item
      self.name = name
      
    def isEmpty(self,stack):
      return len(self.stack)==0

    def push(self,item):
      self.stack.append(item)
      return True

    def pop(self):
      if self.isEmpty(self.stack):
        raise Exception ("Stack is Empty")
      return self.stack.pop()

    def top(self):
      if self.isEmpty(self.stack):
        raise Exception ("Stack is empty")
      return self.stack[0]

    def reverse_string(self):
      name = self.name
      self.stack = []
      for c in  self.name:
        self.push(c)
      reversed_name = ''
      while not self.isEmpty(self.stack):
        reversed_name+=self.pop()
      return reversed_name

#matching

obj = Arraystack([1,2,3,4],5,'hemanth')
print(obj.stack)
print(bool(obj.push(8)))
print(obj.pop())
print(obj.top())
print(obj.reverse_string())

def is_matched(expr):

  lefty='({['
  righty=')}]'

  S = ArrayStack()
  for c in expr:
    if c in lefty:
      S.push(c)
    elif c in righty:
      if S.isEmpty():
        return False
      if righty.index(c)!= lefty.index(S.pop()):
        return False
    
  