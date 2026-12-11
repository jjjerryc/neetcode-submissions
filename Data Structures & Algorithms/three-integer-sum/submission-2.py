class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        sol = set()

        nums.sort()

        for i, n in enumerate(nums):
            if nums[i] == nums[i-1] and i != 0:
                continue
            target = -n
            r, l = i + 1, len(nums) - 1
            while r < l:
                cursum = nums[r] + nums[l]
                if cursum > target:
                    l -= 1
                elif cursum < target:
                    r += 1
                else:
                    sol.add((n, nums[r], nums[l]))
                    l -= 1
                    r += 1

        return [list(s) for s in sol]