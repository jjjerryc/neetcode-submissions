class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        max_dist = 0
        length = len(nums) - 1

        for idx, num in enumerate(nums):
            if idx > max_dist: return False
            max_dist = max(max_dist, idx + num)
            if max_dist > length: return True

        return True