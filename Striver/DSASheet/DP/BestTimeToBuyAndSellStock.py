class Solution:
    # Memory exceed
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        # dp = [0]*(n + 1)
        cache = {}
        def helper(i, buy):
            if i == n:
                return 0
            
            if (i, buy) in cache:
                return cache[(i, buy)]
            
            cache[(i, buy)] = max(
                # Buy
                helper(i + 1, prices[i]),
                # Hold
                helper(i + 1, buy),
                # Sell
                prices[i] - buy,
                0
            )

            return cache[(i, buy)]
            
        return helper(1, prices[0])
    
    def maxProfitMemo(self, prices: list[int]) -> int:
        n = len(prices)
        cache = {}

        def helper(i):
            if i == n:
                return 0
            
            if i in cache:
                return cache[i]
            
            cache[i] = max(
                prices[i],
                helper(i + 1)
            )

            return cache[i]
        profit = 0

        for i in range(n - 1):
            # Find best selling price for all purchase price
            profit = max(
                profit,
                helper(i + 1) - prices[i]
                )
        
        return profit
    
    def maxProfitTab(self, prices: list[int]) -> int:
        n = len(prices)
        
        dp = [0]*n
        min_buy = prices[0]

        for i in range(1, n):
            min_buy = min(min_buy, prices[i])

            dp[i] = max(
                dp[i - 1],
                prices[i] - min_buy
            )
        
        return dp[n - 1]

    def maxProfitOpti(self, prices: list[int]) -> int:
        min_buy = prices[0]
        max_profit = 0

        for price in prices[1:]:
            max_profit = max(max_profit, price - min_buy)
            min_buy = min(min_buy, price)
        
        return max_profit

print(Solution().maxProfit([7,1,5,3,6,4]))