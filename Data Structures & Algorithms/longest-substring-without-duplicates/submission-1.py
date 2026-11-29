class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        right=0
        seq=set()
        maxnum=0
        while right<len(s):
            if s[right] not in seq:
                seq.add(s[right])
                right+=1
                maxnum=max(len(seq),maxnum)
            elif s[right] in seq:
                seq.remove(s[left])
                left+=1
                maxnum=max(len(seq),maxnum)
        return maxnum