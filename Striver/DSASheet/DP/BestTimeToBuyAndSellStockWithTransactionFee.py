class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n = len(prices)
        cache= {}
        def helper(idx, state):
            if idx == n:
                return 0
            
            if (idx, state) in cache:
                return cache[(idx, state)]
            
            na, a = 0, 0
            na = helper(idx + 1, state)

            if state == 0:
                a = - prices[idx] + helper(idx + 1, 1)
            else:
                a = + prices[idx] - fee + helper(idx + 1, 0)
            
            cache[(idx, state)] = max(a, na)
            
            return max(a, na)
        
        return helper(0, 0)