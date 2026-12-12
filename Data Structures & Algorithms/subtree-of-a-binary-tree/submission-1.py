# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        return self.find_node(root, subRoot)
        
    def find_node(self, root: Optional[TreeNode], node: Optional[TreeNode]) -> bool:
        if not root:
            return False

        if root.val == node.val:
            same_tree = self.is_same_tree(root, node)
            if same_tree:
                return True
                
        search_left_res = self.find_node(root.left, node)

        if search_left_res:
           return search_left_res

        return self.find_node(root.right, node)            


    def is_same_tree(self, first_root: Optional[TreeNode], second_root: Optional[TreeNode]) -> bool:
        if not first_root and not second_root:
            return True

        if not first_root or not second_root:
            return False

        if first_root.val != second_root.val:
            return False

        return self.is_same_tree(first_root.left, second_root.left) and self.is_same_tree(first_root.right, second_root.right)        