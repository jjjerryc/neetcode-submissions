class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        unique = set(nums)
        length = 0

        for s in unique:
            if (s-1) not in unique:
                n = 1
                while s+n in unique:
                    n += 1
                length = max(length, n)

        return length
