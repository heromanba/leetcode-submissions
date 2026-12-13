# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        curr_level = deque()
        curr_level.append(root)
        ret = []
        while True:
            curr_rightmost = curr_level[-1]
            ret.append(curr_rightmost.val)
            next_level = deque()
            while curr_level:
                curr_node = curr_level.popleft()
                if curr_node.left:
                    next_level.append(curr_node.left)
                if curr_node.right:
                    next_level.append(curr_node.right)
            if not next_level:
                break
            curr_level = next_level
        return ret


