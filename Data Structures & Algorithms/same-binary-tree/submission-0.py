# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        tree1 = deque([p])
        tree2 = deque([q])

        while tree1 and tree2:
            node1, node2 = tree1.popleft(), tree2.popleft()
            # both positions are empty
            if not node1 and not node2:
                continue
            
            # one is empty other is not
            if not node1 or not node2:
                return False

            if node1.val != node2.val:
                return False
            
            tree1.append(node1.left)
            tree2.append(node2.left)

            tree1.append(node1.right)
            tree2.append(node2.right)

        return not tree1 and not tree2
