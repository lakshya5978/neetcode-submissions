class Solution:
    def calPoints(self, operations: List[str]) -> int:
        res=[]
        for i in operations:
            if i=="C":
                res.pop()
            elif i=="+":
                temp=res[-1] + res[-2]
                res.append(temp)
            elif i=="D":
                res.append(2 * res[-1])
            else:
                res.append(int(i))
        
        return sum(res)
        