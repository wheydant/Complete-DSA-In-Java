class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Buy, Sell, Stay
        dp = {}
        def helper(state, idx):
            if idx >= len(prices):
                return 0
            
            if (state, idx) in dp:
                return dp[(state, idx)]
            
            # skip
            idle = helper(state, idx + 1)
            a = 0, 0
            
            if state == 1:
                #sell
                a = prices[idx] + helper(2, idx + 1)
            elif state == 0:
                # Buy
                a = -prices[idx] + helper(1, idx + 1)
            else:
                a = helper(0, idx + 1)
                
            dp[(state, idx)] = max(idle, a)
            
            return dp[(state, idx)]
            
        return helper(0, 0) #State(0 -> idle, 1 -> bought, 2 -> cooldown), Index