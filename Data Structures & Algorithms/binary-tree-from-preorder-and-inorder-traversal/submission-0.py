# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        res = []
        root = TreeNode(preorder[0])
        '''
        C L
        1 2 3 4
        2 1 3 4

        pre0, pre1, 
        '''
        indexes = {}
        for i in range(len(inorder)):
            indexes[inorder[i]] = i
        self.preIdx = 0
        def helper(l, r):
            if l > r:
                return None
            rootVal = preorder[self.preIdx]
            root = TreeNode(rootVal)
            mid = indexes[rootVal]
            self.preIdx += 1
            root.left = helper(l, mid - 1)
            root.right = helper(mid + 1, r)
            return root
        return helper(0, len(inorder) - 1)