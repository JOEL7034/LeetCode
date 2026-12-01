from typing import Optional


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        heights: dict[Optional[TreeNode], int] = {None: 0}
        stack: list[tuple[TreeNode, bool]] = [(root, False)]
        max_diameter = 0

        while stack:
            node, visited = stack.pop()
            if visited:
                left_h = heights[node.left]
                right_h = heights[node.right]
                max_diameter = max(max_diameter, left_h + right_h)
                heights[node] = 1 + max(left_h, right_h)
            else:
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))

        return max_diameter