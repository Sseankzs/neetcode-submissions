# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:        
        res = root
        left = p if p.val < q.val else q
        right = p if p.val > q.val else q


        # search for the value
        def search(root, left, right):
            nonlocal res

            if not root:
                return None

            if left <= root.val <= right:
                res = root
                return None

            
            if left < root.val:
                search(root.left, left, right)
            else:
                search(root.right, left, right)
            return None
            
        search(root, left.val, right.val)
        return res