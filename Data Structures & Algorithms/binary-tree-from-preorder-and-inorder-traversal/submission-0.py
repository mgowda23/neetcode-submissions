# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preorder_index = 0
        inorder_index_map = {}

        for index, value in enumerate(inorder):
            inorder_index_map[value] = index

        def construct(left, right):
            nonlocal preorder_index

            if left > right:
                return None
            
            root_val = preorder[preorder_index]
            preorder_index += 1
            root = TreeNode(root_val)

            mid = inorder_index_map[root_val]

            # Build the subtrees for left first and then right
            root.left = construct(left, mid-1)
            root.right = construct(mid+1, right)

            return root

        return construct(0, len(inorder)-1)