class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        right=0
        if len(s)==0:
            return 0
        s1=set()
        maxl=1
        while right<len(s):
            while s[right] in s1:
                s1.remove(s[left])
                left+=1
            s1.add(s[right])
            maxl=max(maxl,right-left+1)
            right+=1
        return maxl