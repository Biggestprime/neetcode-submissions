# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 1
        q = deque()
        q.append(root)
        lgst = {}
        lgst[root] = root.val

        while q:
            curr = q.popleft()

            if curr.left:
                if curr.left.val >= lgst[curr]:
                    lgst[curr.left] = curr.left.val
                    res += 1
                else:
                    lgst[curr.left] = lgst[curr]

                q.append(curr.left)

            if curr.right:
                if curr.right.val >= lgst[curr]:
                    lgst[curr.right] = curr.right.val
                    res += 1
                else:
                    lgst[curr.right] = lgst[curr]
                q.append(curr.right)
        return res                            

                