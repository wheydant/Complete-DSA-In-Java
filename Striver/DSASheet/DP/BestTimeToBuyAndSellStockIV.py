class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        cache = {}
        def helper(idx, state, k):
            if idx == n or k == 0:
                return 0
            
            if (idx, state, k) in cache:
                return cache[(idx, state, k)]
            
            na, a = 0, 0
            # No action
            na = helper(idx + 1, state, k)

            # Action
            if state == 0:
                # Buy
                a = - prices[idx] + helper(idx + 1, 1, k)
            else:
                a = prices[idx] + helper(idx + 1, 0, k - 1)
            
            cache[(idx, state, k)] = max(a, na)
            
            return max(a, na)

        return helper(0, 0, k) #Index, state(0 -> free, 1 -> in txn), bought price