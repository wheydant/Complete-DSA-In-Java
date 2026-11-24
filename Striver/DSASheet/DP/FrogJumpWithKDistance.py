class Solution:
    def frogJump(self, heights, k):
        n = len(heights)
        dp = [float('inf')]*(n + 1)
        def helper(i):
            if i == n - 1:
                dp[i] = 0
                return dp[i]
            
            mini = float('inf')

            if dp[i] != float('inf'):
                return dp[i]

            for j in range(1, k + 1):
                if i + j < n:
                    mini = min(mini, (abs(heights[i] - heights[i + j]) + helper(i + j)))
            
            dp[i] = mini

            return dp[i]
        
        return helper(0)