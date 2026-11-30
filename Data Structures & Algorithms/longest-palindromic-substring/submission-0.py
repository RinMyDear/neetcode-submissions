class Solution:
    def longestPalindrome(self, s: str) -> str:
        length=len(s)
        def expand(left,right):
            while left>=0 and right<length and s[left]==s[right]:
                left-=1
                right+=1
            return s[left+1:right]
        result=""
        for i in range(length):
            odd=expand(i,i)
            if len(odd)>len(result):
                result=odd
            even=expand(i,i+1)
            if len(even)>len(result):
                result=even
        return result