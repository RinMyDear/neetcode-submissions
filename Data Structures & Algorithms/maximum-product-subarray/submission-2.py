class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minp=1
        maxp=1
        allmax=-2**30
        for num in nums:
            maxp,minp=(max(maxp*num,minp*num,num),min(minp*num,maxp*num,num))
            allmax=max(maxp,allmax)
        return allmax