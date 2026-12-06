# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        sum = 1
        li = []
        if root == None:
            return 0
        stack = [(root,sum)]
        md = 0
        while (len(stack)!= 0):
            
            r, depth = stack.pop()
            md = max(md, depth)
            if r is not None:
                left = None
                right = None
                if r.left is not None:
                    stack.append((r.left,depth+1))
                if r.right is not None:
                    stack.append((r.right,depth+1))
                
                    
                
                
                li.append(r)

        return md



        