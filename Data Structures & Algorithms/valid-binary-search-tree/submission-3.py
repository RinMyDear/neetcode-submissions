# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        valid=True
        def dfs(n,lb,ub):
            nonlocal valid
            if n==None:
                return True
            if lb>=n.val or ub<=n.val:
                valid=False
            else:  
                return ((dfs(n.left,lb,n.val)) and (dfs(n.right,n.val,ub)))
            


        dfs(root,-1000000,1000000)
        return valid