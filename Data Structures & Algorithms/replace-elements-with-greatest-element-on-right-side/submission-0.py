class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        i=len(arr)-1
        max_val=-1
        while (i>=0):
            if (i==len(arr)-1):
                max_val=arr[i]
                arr[i]=-1
                i-=1
            else:
                temp=arr[i]
                arr[i]=max_val
                max_val=max(max_val,temp)
                i-=1
        return arr

        