class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [float('inf')]*(n + 5)
        def helper(i):
            if i >= n:
                dp[i] = 0
                return dp[i]
            
            if dp[i] != float('inf'):
                return dp[i]

            take = nums[i] + helper(i + 2)
            notake = helper(i + 1)

            dp[i] = max(take, notake) 

            return dp[i]
        
        return helper(0)