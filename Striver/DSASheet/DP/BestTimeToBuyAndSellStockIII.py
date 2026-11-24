class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Buy, Sell, Stay
        dp = {}
        def helper(state, txn, idx):
            if txn == 2 or idx >= len(prices):
                return 0
            
            if (state, txn, idx) in dp:
                return dp[(state, txn, idx)]
            
            # skip
            idle = helper(state, txn, idx + 1)
            buy, sell = 0, 0
            
            if state == 1:
                #sell
                sell = prices[idx] + helper(0, txn + 1, idx + 1)
            else:
                # Buy
                buy = -prices[idx] + helper(1, txn, idx + 1)
                
            dp[(state, txn, idx)] = max(sell, idle, buy)
            
            return dp[(state, txn, idx)]
            
        return helper(0, 0, 0) #State(0 -> idle, 1 -> bought), Transactions(0, 1, 2), Index

print(Solution().maxProfit([3,3,5,0,0,3,1,4]))