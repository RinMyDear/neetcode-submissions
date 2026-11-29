class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        set1=set(nums)
        longest=0
        for i in set1:
            current=0
            if (i-1) not in set1:
                nextone=i
                while nextone in set1:
                    current+=1
                    nextone+=1
                longest=max(longest,current)
        return longest