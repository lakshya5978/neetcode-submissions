class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cnt={}
        for i in s:
            if i in cnt:
                cnt[i]+=1
            else:
                cnt[i]=1
        for j in t:
            if j in cnt:
                cnt[j]-=1
            else:
                cnt[j]=1
        res={key for key,value in cnt.items() if value!=0}
        return True if len(res)==0 else False
        