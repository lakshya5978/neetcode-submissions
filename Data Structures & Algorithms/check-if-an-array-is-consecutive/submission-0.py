class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        start=min(nums)
        search_set=set(nums)

        for i in range(len(nums)):
            if (start+i) not in search_set:
                return False
        
        return True


