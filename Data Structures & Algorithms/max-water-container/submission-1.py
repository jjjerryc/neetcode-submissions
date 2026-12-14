class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l, r = 0, len(heights) - 1
        largest = r*min(heights[r], heights[l])

        while r - l > 1:
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

            if (r - l)*min(heights[r], heights[l]) > largest:
                largest = (r - l)*min(heights[r], heights[l])

        return largest