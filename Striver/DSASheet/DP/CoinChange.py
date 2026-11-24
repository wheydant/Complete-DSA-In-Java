class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # Take same, Donot take
        n = len(coins)
        cache = {}
        def helper(i, curAmt):
            if curAmt == amount:
                return 0
            if i == n or curAmt > amount:
                return float('inf')
            
            if (i, curAmt) in cache:
                return cache[(i, curAmt)]
            nottake = helper(i + 1, curAmt)
            take = float('inf')

            if curAmt + coins[i] <= amount:
                take = 1 + helper(i, curAmt + coins[i])
            
            cache[(i, curAmt)] = min(nottake, take)
            
            return min(nottake, take)
        ans = helper(0, 0)
        return ans if ans != float('inf') else -1