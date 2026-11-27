class Solution:
    def splitBST(self, root: Optional[TreeNode], target: int) -> List[Optional[TreeNode]]:
            
        def split_tree(node, target):
            if not node:
                return [None, None]
            
            if node.val <= target:
                ltree, rtree = split_tree(node.right, target)
                node.right = ltree
                return [node, rtree]
            
            else:
                ltree, rtree = split_tree(node.left, target)
                node.left = rtree
                return [ltree, node]

        
        return split_tree(root, target)




            

