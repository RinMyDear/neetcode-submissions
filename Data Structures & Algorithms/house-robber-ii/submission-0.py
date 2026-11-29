class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        def search(n):
            prev2=0
            prev1=0
            for house in n:
                current=max(prev1,prev2+house)
                prev2=prev1
                prev1=current
            return current
        return max(search(nums[1:]),search(nums[:-1]))