class Solution:
    def RodCutting(self, price, n):
        cache = {}
        def helper(i, totallen):
            if i == n:
                return 0
            if (i, totallen) in cache:
                return cache[(i, totallen)]
            nottake = helper(i + 1, totallen)
            take = 0
            if totallen + (i + 1) <= n:
                take = price[i] + helper(i, totallen + (i + 1))
            cache[(i, totallen)] = max(take, nottake)
            return cache[(i, totallen)]
        return helper(0, 0)