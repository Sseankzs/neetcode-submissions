# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(top, leftbound, rightbound):
            # if the node is the leaf node
            if not top:
                return True
            # if the node is not a binary node
            if not (leftbound < top.val and rightbound > top.val):
                return False
            
            # try further nodes
            return valid(top.left, leftbound, top.val) and valid(top.right, top.val, rightbound)
        return valid(root, float("-inf"), float("inf"))
