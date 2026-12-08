class Solution:
    def merge(self, nums1, m, nums2, n):

        right = m + n - 1

        while n > 0:

            if m > 0 and nums1[m-1] > nums2[n-1]:
                nums1[right] = nums1[m-1]
                m -= 1

            else:
                nums1[right] = nums2[n-1]
                n -= 1

            right -= 1

        return nums1

import unittest

class TestMerge(unittest.TestCase):

    def test_example1(self):
        nums1 = [1, 2, 3, 0, 0, 0]
        nums2 = [2, 5, 6]

        Solution().merge(nums1, 3, nums2, 3)

        self.assertEqual(nums1, [1, 2, 2, 3, 5, 6])

    def test_example2(self):
        nums1 = [1]
        nums2 = []

        Solution().merge(nums1, 1, nums2, 0)

        self.assertEqual(nums1, [1])


if __name__ == "__main__":
    unittest.main()