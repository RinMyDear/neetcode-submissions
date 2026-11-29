# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        found=False
        def SameTree(n,m):
            if n is None and m is not None:
                return False
            if n is None and m is None:
                return True
            if n is not None and m is None:
                return False
            if n.val!=m.val:
                return False
            return (SameTree(n.left,m.left) and SameTree(n.right,m.right))
        def dfs(n):
            nonlocal found
            if n==None:
                return
            if SameTree(n,subRoot)==True:
                found=True
            dfs(n.left)
            dfs(n.right)
        dfs(root)
        return found