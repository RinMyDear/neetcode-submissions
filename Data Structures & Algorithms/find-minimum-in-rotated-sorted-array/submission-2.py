class Solution:
    def findMin(self, nums: List[int]) -> int:
        left=0
        right=len(nums)-1
        while left<right:
            mid=(left+right)//2
            if nums[left]<nums[right]:
                return nums[left]
            else:
                if nums[mid]>nums[right]:
                    left=(left+right)//2+1
                else:
                    right=mid
        return nums[left]
