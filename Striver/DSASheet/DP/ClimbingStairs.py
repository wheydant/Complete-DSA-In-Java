class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [float('inf')]*(n + 1)
        def helper(n):
            if n < 0:
                dp[n] = 0
                return dp[n]
            
            if n == 0:
                dp[n] = 1
                return dp[n]
            
            if dp[n] != float('inf'):
                return dp[n]
            
            dp[n] = helper(n - 1) + helper(n - 2) 
            
            return dp[n]
        
        return helper(n)