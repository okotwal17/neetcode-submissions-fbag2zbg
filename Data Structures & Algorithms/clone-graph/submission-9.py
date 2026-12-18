"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}
        def clone(n):
            if not n:
                return None
            if n in oldToNew:
                return oldToNew[n]
            newNode = Node(n.val)
            oldToNew[n] = newNode
            for neighbor in n.neighbors:
                newNode.neighbors.append(clone(neighbor))
            return newNode
        return clone(node)
