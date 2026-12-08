class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums):

        if not nums:
            return None

        mid = len(nums) // 2

        root = TreeNode(nums[mid])

        root.left = self.sortedArrayToBST(nums[:mid])
        root.right = self.sortedArrayToBST(nums[mid+1:])

        return root

from collections import deque

def printTree(root):
    if not root:
        return

    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node:
            print(node.val, end=" ")
            queue.append(node.left)
            queue.append(node.right)
        else:
            print("None", end=" ")

nums = [-10, -3, 0, 5, 9]

result = Solution().sortedArrayToBST(nums)

print("Input:", nums)
print("BST:", end=" ")
printTree(result)