# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        # def helper(node):
        #     if not node:
        #         return
        #     helper(node.left)
        #     helper(node.right)
        #     res.append(node.val)
            
        # helper(root)
        # return res
        stack = [(root, False)]
        res = []
        while stack:
            curr, v = stack.pop()
            if curr:
                if v:
                    res.append(curr.val)
                else:
                    stack.append((curr, True))
                    stack.append((curr.right, False))
                    stack.append((curr.left, False))
        return res

