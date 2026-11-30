# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.dfs_calc(root)
        return self.dfs_max(root)

    def dfs_calc(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        lft = self.dfs_calc(root.left)
        rgt = self.dfs_calc(root.right)
        root.val = lft + rgt
        return max(lft, rgt) + 1

    def dfs_max(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        lft = self.dfs_max(root.left)
        rgt = self.dfs_max(root.right)

        return max(max(lft, rgt), root.val) 