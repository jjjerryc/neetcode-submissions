class Solution:
    def rob(self, nums: List[int]) -> int:
        
        length = len(nums)
        if length == 1: return nums[0]
        if length == 2: return max(nums[0], nums[1])

        memo = [0]*length
        memo[0], memo[1] = nums[0], max(nums[0], nums[1])

        for i in range(2, length):

            memo[i] = max(memo[i-1], memo[i-2] + nums[i])

        return memo[-1]