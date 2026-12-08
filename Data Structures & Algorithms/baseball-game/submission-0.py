class Solution:
    def calPoints(self, operations: List[str]) -> int:
        arr=[]
        for i in operations:
            if i != "+" and i != "D" and i != "C":
                arr.append(int(i))
            elif  i == "D":
                arr.append(2*arr[-1])
            elif i =="C":
                arr.pop()
            elif i=="+":
                new_ele=arr[-2]+arr[-1]
                arr.append(new_ele)

        return sum(arr)


        