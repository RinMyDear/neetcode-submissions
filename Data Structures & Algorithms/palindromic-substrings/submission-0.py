class Solution:
    def countSubstrings(self, s: str) -> int:
        length=len(s)
        def check(left,right):
            count=0
            while left>=0 and right<length and s[left]==s[right]:
                left-=1
                right+=1
                count+=1
            return count
        allcount=0
        for index in range(length):
            odd=check(index,index)
            even=check(index,index+1)
            allcount+=odd+even
        return allcount