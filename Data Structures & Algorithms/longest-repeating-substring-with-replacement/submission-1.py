class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        right=0
        mostfreq=0
        count={}
        maxlen=0
        while right<len(s):
            count[s[right]]=count.get(s[right],0)+1
            mostfreq=max(mostfreq,count[s[right]])
            while right-left+1-mostfreq>k:
                count[s[left]]-=1
                left+=1
                mostfreq=max(count.values())
            maxlen=max(maxlen,right-left+1)
            right+=1
        return maxlen