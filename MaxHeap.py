class MaxHeap:
    def __init__(self,capacity):
        self.storage=[0]*capacity
        self.capacity=capacity
        self.size=0

    def getParentIndex(self,index):
        return (index-1)//2

    def getLeftIndex(self,index):
        return 2*index + 1

    def getRightIndex(self,index):
        return 2*index+2

    def hasParent(self,index):
        return self.getParentIndex(index)

    def hasLeftChild(self,index):
        return self.getLeftIndex(index)<self.size
        
    def hasRightChild(self,index):
        return self.getRightIndex(index)<self.size

    def parent(self,index):
        return self.storage[self.getParentIndex(index)]

    def leftChild(self,index):
        return self.storage[self.getLeftIndex(index)]
        
    def rightChild(self,index):
        return self.storage[self.getRightIndex(index)]

    def isFull(self):
        return self.size==self.capacity

    def swap(self,index1,index2):
        self.storage[index1],self.storage[index2] = self.storage[index2],self.storage[index1]

    def insert(self,data):
        if self.isFull():
            raise Exception("heap is full")
        self.storage[self.size]=data
        self.size+=1
        self.heapifyUp()

    def heapifyUp(self):
        index=self.size-1
        while self.hasParent(index) and self.parent(index)<self.storage[index]:
            self.swap(self.getParentIndex(index),index)
            index=self.getParentIndex(index)

    def removeMax(self):
        if self.size==0:
            raise Exception("heap is empty")
        data = self.storage[0]
        self.storage[0]=self.storage[self.size-1]
        self.size-=1
        self.heapifyDown()
        return data

    def heapifyDown(self):
        index=0
        while self.hasLeftChild(index):
            largerChildIndex = self.getLeftIndex(index)
            if self.hasRightChild(index) and self.rightChild(index)>self.leftChild(index):
                largerChildIndex=self.getRightIndex(index)
            if self.storage[index]>self.storage[largerChildIndex]:
                return 
            else:
                self.swap(index,largerChildIndex)
                index=largerChildIndex

    def getMax(self):
        if self.size==0:
            raise Exception("heap is empty")
        return self.storage[0]

if __name__=="__main__":
    initial_elements=[2,4,6,8,10,12,14,16,18]
    max_heap=MaxHeap(len(initial_elements)+10)

    for element in initial_elements:
        max_heap.insert(element)

    print("max heap after construction",max_heap.storage[:max_heap.size])

    new_element=15
    max_heap.insert(new_element)
    print(max_heap.storage[:max_heap.size])

    print("Maximum element in the heap:",max_heap.getMax())

    first_removal=max_heap.removeMax()
    print(max_heap.storage[:max_heap.size])





        

        