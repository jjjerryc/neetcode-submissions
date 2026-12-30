class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        if amount == 0: return 0
        memo = [-1]*(amount + 1)
        memo[0] = 0

        for i in range(1, amount + 1):
            candidate = []
            for coin in coins:
                if i < coin:
                    continue
                elif i == coin:
                    memo[i] = 1
                if memo[i-coin] > -1:
                    candidate.append(memo[i-coin] + 1)
            if candidate:
                memo[i] = min(candidate)

        return memo[-1]
