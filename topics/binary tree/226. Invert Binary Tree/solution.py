# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None
        
        stack = [root]
        li =[]
        while len(stack)!=0:
            r = stack.pop()
            r.left, r.right = r.right, r.left
            if r.left is not None:
                stack.append(r.left)
            if r.right is not None:
                stack.append(r.right)
            li.append(r.val)

        return root