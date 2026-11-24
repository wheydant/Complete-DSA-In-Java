class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n = len(coins)
        # coins.sort()
        cache = {}
        def helper(i, cursum):
            if cursum == amount:
                return 1
            if i == n:
                return 0
            
            if (i, cursum) in cache:
                return cache[(i, cursum)]
            # Not take
            nottake = helper(i + 1, cursum)
            # take
            take = 0
            if coins[i] + cursum <= amount:
                take = helper(i, cursum + coins[i])

            cache[(i, cursum)] = take + nottake
            
            return take + nottake
        return helper(0, 0)