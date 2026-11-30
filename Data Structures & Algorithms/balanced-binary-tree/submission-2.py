# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.height(root)[0]

    def height(self, root: Optional[TreeNode]):
        if not root:
            return [True, 0]
        
        lft = self.height(root.left)
        rgt = self.height(root.right)
        balanced = lft[0] and rgt[0] and abs(lft[1] - rgt[1]) <= 1 
        return [balanced, 1 + max(lft[1], rgt[1])]    