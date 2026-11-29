class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        target=sum(nums)/2
        length=len(nums)
        if int(target)!=target:
            return False
        dp=[0]*length
        possible=set()
        possible.add(0)
        for i in range(length):
            for j in possible.copy():
                possible.add(j+nums[i])
            if target in possible:
                return True
        return False
