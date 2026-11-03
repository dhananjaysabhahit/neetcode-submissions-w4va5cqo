# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
    

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        maxH = 0
        def height(root):
            nonlocal maxH

            if not root:
                return 0
            # calculate length

            leftH = height(root.left)

            rightH = height(root.right)
            
            maxH = max(maxH,leftH+rightH)

            return 1+ max(leftH,rightH)


        height(root)
        return maxH



            
        