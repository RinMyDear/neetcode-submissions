class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count={0:0,1:0,2:0}
        for num in nums:
            count[num]+=1
        list1=[0]*count[0]
        list2=[1]*count[1]
        list3=[2]*count[2]
        nums.clear()
        nums.extend(list1)
        nums.extend(list2)
        nums.extend(list3)