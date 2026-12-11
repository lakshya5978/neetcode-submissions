class Solution:
    def isValid(self, s: str) -> bool:
        res=[]
        open_braces={')':'(', '}':'{', ']':'['}

        for i in s:
            if i in open_braces.values():
                res.append(i)
            else:
                if (len(res)>0) and (res[-1] == open_braces[i]):
                    res.pop()
                else:
                    return False
        
        return True if len(res)==0 else False
        