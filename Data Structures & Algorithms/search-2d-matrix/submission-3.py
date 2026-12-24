class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        r=len(matrix)
        l=len(matrix[0])
        mid=(r*l-1)//2
        left=0
        right=r*l-1
        while left<=right:
            if matrix[mid//l][mid%l]==target:
                return True
            elif matrix[mid//l][mid%l]<target:
                left=mid+1
                mid=(left+right)//2
            elif matrix[mid//l][mid%l]>target:
                right=mid-1
                mid=(left+right)//2
        return False