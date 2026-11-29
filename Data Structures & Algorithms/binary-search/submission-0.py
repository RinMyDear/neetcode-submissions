class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=0
        right=len(nums)-1
        mid=(left+right)//2
        while left<=right:
            mid=(left+right)//2
            if nums[mid]>target:
                leftseq=nums[left:mid]
                right=mid-1
                continue
            elif nums[mid]<target:
                leftseq=nums[mid:right]
                left=mid+1
                continue
            elif nums[mid]==target:
                return mid
        return -1