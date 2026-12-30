class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        path, ans = [], []
        length = len(nums)

        def backtracking(idx):
            if idx >= length:
                ans.append(path[:])
                return

            path.append(nums[idx])
            backtracking(idx+1)
            path.pop()
            backtracking(idx+1)

        backtracking(0)
        return ans

