class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        path, ans = [], []

        def backtracking(idx):
            if idx >= len(nums):
                ans.append(path[:])
                return

            path.append(nums[idx])
            backtracking(idx+1)
            path.pop()
            backtracking(idx+1)

        backtracking(0)
        return ans

