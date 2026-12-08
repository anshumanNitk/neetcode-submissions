class MinStack:

    def __init__(self):
        self.arr1=[]
        self.arr2=[]

    def push(self, val: int) -> None:
        self.arr1.append(val)
        if len(self.arr2)==0:
            self.arr2.append(val)
        else:
            self.arr2.append(min(self.arr2[-1], val))

    def pop(self) -> None:
        if len(self.arr1)>0:
            self.arr1.pop()
            self.arr2.pop()

    def top(self) -> int:
        if len(self.arr1)>0:
            return self.arr1[-1]
        
    def getMin(self) -> int:
        if len(self.arr2)>0:
            return self.arr2[-1]
