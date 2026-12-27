"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if not node: return None
        q = deque([node])
        graph = {}
        graph[node] = Node(node.val)

        while q:
            cur_node = q.popleft()
            for neighbor in cur_node.neighbors:
                if neighbor not in graph:
                    graph[neighbor] = Node(neighbor.val)
                    q.append(neighbor)

                graph[cur_node].neighbors.append(graph[neighbor])

        return graph[node]