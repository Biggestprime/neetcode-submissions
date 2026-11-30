# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        height = self.height(root)
        return height != 100000

    def height(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        lft = self.height(root.left)
        rgt = self.height(root.right)

        return 100000 if abs(lft - rgt) > 1 or lft == 100000 or rgt == 100000 else max(lft, rgt) + 1    