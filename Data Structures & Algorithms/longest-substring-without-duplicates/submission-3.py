class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        right=1
        maxl=1
        if len(s)==0:
            return 0
        while right<len(s):
            while s[right] in s[left:right]:
                left+=1
            maxl=max(maxl,right-left+1)
            right+=1
        return maxl