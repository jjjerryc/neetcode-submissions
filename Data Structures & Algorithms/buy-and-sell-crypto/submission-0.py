from collections import deque

class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        best = left = 0
        for right in range(len(prices)):
            best = max(best, (prices[right] - prices[left]))
            if prices[right] < prices[left]:
                left = right

        return best


        