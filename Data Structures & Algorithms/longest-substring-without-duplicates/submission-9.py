class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count=set()
        left=0
        right=1
        if len(s)==0:
            return 0
        count.add(s[left])
        maximum=1
        curr=1
        while right<len(s):
            if s[right] not in count:
                count.add(s[right])
                curr+=1
            else:
                while s[right] in count:
                    count.remove(s[left])
                    left+=1
                    curr-=1
                count.add(s[right])
                curr+=1
            maximum=max(maximum,curr)
            right+=1
        return maximum
