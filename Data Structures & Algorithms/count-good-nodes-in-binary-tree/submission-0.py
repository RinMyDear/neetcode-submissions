# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count=0
        def dfs(n,lb):
            nonlocal count
            if n==None:
                return
            if n.val>=lb:
                count+=1
            newlb=max(n.val,lb)
            dfs(n.left,newlb)
            dfs(n.right,newlb)
        dfs(root,root.val)
        return count