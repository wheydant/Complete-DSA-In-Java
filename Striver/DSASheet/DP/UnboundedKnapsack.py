class Solution:
    def unboundedKnapsack(self, wt, val, n, W):
        cache = {}
        def helper(i, curWt):
            if i == n:
                return 0
            if (i, curWt) in cache:
                return cache[(i, curWt)]
            nottake = helper(i + 1, curWt)
            take = 0
            if curWt + wt[i] <= W:
                take = val[i] + helper(i, curWt + wt[i])

            cache[(i, curWt)] = max(nottake, take)
            return cache[(i, curWt)]
        return helper(0, 0)

print(Solution().unboundedKnapsack([2, 4, 6], [5, 11, 13], 3, 10))