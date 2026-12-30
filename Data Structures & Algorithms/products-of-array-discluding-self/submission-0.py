class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        product = 1
        zero = -1
        for i in range(len(nums)):
            if nums[i] == 0 and zero != -1:
                return [0]*len(nums)
            elif nums[i] == 0 and zero == -1:
                zero = i
            else:
                product*=nums[i]

        ans = []

        for i in range(len(nums)):
            if zero == -1:
                ans.append(product//nums[i])
            else:
                if i != zero:
                    ans.append(0)
                else:
                    ans.append(product)

        return ans
        