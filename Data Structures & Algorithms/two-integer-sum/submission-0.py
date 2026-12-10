class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        d = {}

        for i, n in enumerate(nums):
            sub = target - n
            if sub in d:
                return [d[sub], i]
            
            d[n] = i

        