class Solution:
    def nonAdjacent(self, nums):
        n = len(nums)
        dp = [float('inf')]*(n + 1)
        def helper(i):
            if i >= n:
                if i < n:
                    dp[i] = 0
                return 0
            
            if dp[i] != float('inf'):
                return dp[i]
            
            take = nums[i] + helper(i + 2)
            nottake = helper(i + 1)
            dp[i] = max(take, nottake)
            return dp[i]
        return helper(0)