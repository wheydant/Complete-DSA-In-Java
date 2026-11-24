class Solution:
    def knapsack01(self, wt, val, n, W):
        cache = {}
        def helper(i, curwt):
            if i == n or curwt > W:
                return 0
            
            if (i, curwt) in cache:
                return cache[(i, curwt)]
            
            nottake = helper(i + 1, curwt)
            take = 0
            if curwt + wt[i] <= W:
                take = val[i] + helper(i + 1, curwt + wt[i])
            
            cache[(i, curwt)] = max(nottake, take)

            return cache[(i, curwt)]
        return helper(0, 0)