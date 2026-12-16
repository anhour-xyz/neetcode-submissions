"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return node
        visit = {}
        visit[node] = Node(node.val)
        q = deque()
        q.append(node)
        while q:
            for _ in range(len(q)):
                n = q.popleft()
                for nei in n.neighbors:
                    if nei not in visit:
                        visit[nei] = Node(nei.val)
                        q.append(nei)
                    visit[n].neighbors.append(visit[nei])
        return visit[node]