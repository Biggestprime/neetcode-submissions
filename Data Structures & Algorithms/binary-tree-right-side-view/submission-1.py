# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        que = deque()
        que.append(root)
        
        res = []
        while que:
            temp_list = []
            while que:
                temp_list.append(que.popleft())

            for node in temp_list:
                if node.left:
                   que.append(node.left)
                if node.right:
                    que.append(node.right)
            if temp_list: 
               res.append(temp_list[-1].val)               
        return res
