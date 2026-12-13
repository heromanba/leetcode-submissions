"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
from collections import deque
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return root
        # bfs
        curr_level = deque()
        curr_level.append(root)
        while True:
            next_level = deque()
            while curr_level:
                # print(curr_level)
                curr_node = curr_level.popleft()
                if curr_node.left:
                    next_level.append(curr_node.left)
                if curr_node.right:
                    next_level.append(curr_node.right)
                if curr_level:
                    curr_node.next = curr_level[0]
            if not next_level:
                break
            curr_level = next_level
        return root
            
