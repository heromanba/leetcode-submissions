# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        def buildFunc(inorder, in_start, in_end, postorder, post_start, post_end):
                
            # inorder [leftsubtree, root, rightsubtree]
            # postord [leftsubtree, rightsubtree, root]
            if in_start >= in_end and post_start >= post_end:
                return None
            root = TreeNode(val=postorder[post_end-1])
            # find root idx in inorder
            for i in range(in_start, in_end):
                if inorder[i] == root.val:
                    root_inorder_idx = i
                    break
            left_subtree_len = root_inorder_idx - in_start

            root.left = buildFunc(inorder, in_start, root_inorder_idx, postorder, post_start, post_start+left_subtree_len)
            root.right = buildFunc(inorder, root_inorder_idx+1, in_end, postorder, post_start+left_subtree_len, post_end-1)
            return root
        return buildFunc(inorder, 0, len(inorder), postorder, 0, len(postorder))
