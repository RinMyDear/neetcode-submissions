class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        newlist=[]
        for list1 in matrix:
            newlist.extend(list1)
        left=0
        right=len(newlist)-1
        while left<=right:
            mid=(left+right)//2
            if newlist[mid]<target:
                left=mid+1
            elif newlist[mid]>target:
                right=mid-1
            elif newlist[mid]==target:
                return True
        return False