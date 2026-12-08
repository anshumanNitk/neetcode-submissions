class DynamicArray:
    
    def __init__(self, capacity: int):
        self.length=0
        self.arr=[0]*capacity
        self.capacity=capacity

    def get(self, i: int) -> int:
        if i<self.length:
            return self.arr[i]


    def set(self, i: int, n: int) -> None:
        if i < self.length:
            self.arr[i]=n


    def pushback(self, n: int) -> None:
        if self.length== self.capacity:
            self.resize()
        self.arr[self.length]=n
        self.length+=1


    def popback(self) -> int:
        if self.length>0:
            answer=self.arr[self.length-1]
            self.length =self.length-1
            return answer

    def resize(self) -> None:
        self.capacity=new_capacity=2*self.capacity
        arr2=[0]*new_capacity
        for i in range(self.length):
            arr2[i]=self.arr[i]
        self.arr=arr2


    def getSize(self) -> int:
        return self.length
    
    def getCapacity(self) -> int:
        return self.capacity
