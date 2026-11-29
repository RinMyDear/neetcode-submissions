class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s1=set()
        for num in nums:
            s1.add(num)
        longest=0
        for num in nums:
            if num-1 not in s1:
                long=1
                nextn=num+1
                while nextn in s1:
                    long+=1
                    nextn+=1
                longest=max(longest,long)
        return longest