class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set1=set(nums)
        list1=list(set1)
        if len(list1)==len(nums):
            return False
        else:
            return True