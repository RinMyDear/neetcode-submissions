class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        found=False
        left=0
        right=m*n-1
        mid=(left+right)//2
        while left<=right:
            if matrix[mid//n][mid%n]>target:
                right=mid-1
                mid=(left+right)//2
            elif matrix[mid//n][mid%n]<target:
                left=mid+1
                mid=(left+right)//2
            elif matrix[mid//n][mid%n]==target:
                found=True
                return found
        return found