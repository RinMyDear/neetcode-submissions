"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clones=dict()
        def dfs(n):
            if n in clones:
                return clones[n]
            newnode=Node(n.val)
            clones[n]=newnode
            for i in n.neighbors:
                newneighbor=dfs(i)
                newnode.neighbors.append(newneighbor)
            return newnode
        if node is None:
            return None
        return dfs(node)