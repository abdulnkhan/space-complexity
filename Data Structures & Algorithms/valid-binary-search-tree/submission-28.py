# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def valid(left, curr, right):
            if not curr:
                return True
            if not(left < curr.val < right):
                return False

            return valid(curr.val, curr.right, right) and valid(left, curr.left, curr.val)
        
        return valid(float("-inf"), root, float("+inf"))

    