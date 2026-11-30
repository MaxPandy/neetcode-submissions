# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diam=0
        
        def level(root):
            nonlocal max_diam

            if root is None:
                return [0,0]

            left,right=0,0
            if root.left:
                left=1+max(level(root.left))
            if root.right:
                right=1+max(level(root.right))
            max_diam=max(max_diam,left+right)
            return [left,right]

        level(root)
        return max_diam