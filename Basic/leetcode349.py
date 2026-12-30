class Solution:
    def intersection(self, nums1, nums2):
        s = set(nums1)
        result = set()

        for num in nums2:
            if num in s:
                result.add(num)

        return list(result)