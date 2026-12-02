class ArrayDeque:
  def __init__(self,capacity=10):
    self._data = [None]*capacity
    self._size = 0
    self._front = 0
    self._capacity = capacity

  def __len__(self):
    return self._size

  def is_empty(self):
    return self._size == 0

  def is_full(self):
    return self._size == self._capacity

  def add_first(self,e):
    if self.is_full():
      raise IndexError("deque is full")
    self._front = (self._front - 1)%self._capacity 
    self._data[self._front] = e
    self._size += 1

  def add_last(self,e):
    if self.is_full():
      raise IndexError("Deque is full")
    avail = (self._front + self._size)%self._capacity
    self._data[avail] = e
    self._size += 1

  def delete_first(self):
    if self.is_empty():
      raise IndexError("Deque is empty")
    answer = self._data[self._front]
    self._data[self._front]=None
    self._front = (self._front+1)%self._capacity
    self._size+=1
    return answer

  def delete_last(self):
    if self.is_empty():
      raise IndexError("Deque is empty")
    back = (self._front+self._size-1)%self._capacity
    answer = self._data[back]
    self._data[back]=None
    self._size -=1
    return answer

  def first(self):
    if self.is_empty():
      raise IndexError("deque is empty")
    return self._data[self._front]

  def last(self):
    if self.is_empty():
      raise IndexError("deque is empty")
    back = (self._front+self._size-1)%self._capacity
    return self._data[back]

  def print_deque(self):
    if self.is_empty():
      raise IndexError("Deque is empty")
    else:
      index = self._front
      elements=[]
      for _ in range(self._size):
        elements.append(self._data[index])
        index = (index+1)%self._capacity
      print("Deque contents : ",elements)


obj1 = ArrayDeque()
print(obj1.__len__())
print(obj1.is_empty())
print(obj1.is_full())
print(obj1.add_first(2))
print(obj1.add_first(3))
print(obj1.add_last(5))
print(obj1.delete_first())
print(obj1.delete_last())
print(obj1.first())
print(obj1.last())
print(obj1.print_deque())