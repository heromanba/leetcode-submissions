# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        res = 0
        def preorder(node, curr_sum):
            nonlocal res
            if not node.left and not node.right:
                res += int(curr_sum + str(node.val))
                return
            if node.left:
                preorder(node.left, curr_sum+str(node.val))
            if node.right:
                preorder(node.right, curr_sum+str(node.val))
        preorder(root, '')
        return res
