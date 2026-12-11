class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cnt={}
        for n in nums:
            if n in cnt:
                return True
            else:
                cnt[n]=1
        return False