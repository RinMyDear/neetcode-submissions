class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        p1=1
        p2=len(numbers)
        while numbers[p1-1]+numbers[p2-1]!=target:
            if numbers[p1-1]+numbers[p2-1]>target:
                p2-=1
            elif numbers[p1-1]+numbers[p2-1]<target:
                p1+=1
        return [p1,p2]