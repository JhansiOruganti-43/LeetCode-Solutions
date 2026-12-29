# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode) -> List[int]:
        if not root:
            return []
        sol1 = [root]
        sol2 = []
        while sol1:
            node = sol1.pop()
            sol2.append(node.val)
            if node.left:
                sol1.append(node.left)
            if node.right:
                sol1.append(node.right)
        return sol2[::-1]
        