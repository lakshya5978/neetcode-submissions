class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if (len(nums)==0):
            return 0


        i=0
        j=max(0,len(nums)-1)

        while nums[j]==val:
            if (j==0):
                return 0 if nums[j]==val else 1 
            j=j-1
                    

        while(i<j):
            if nums[i]==val:
                nums[i]=nums[j]
                nums[j]=val
                while nums[j]==val:
                    j=j-1
                    
            i+=1
        
        k=0
        for i in nums:
            if i!=val:
                k+=1
        return k

        