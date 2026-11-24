class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp = [0] * (len(triangle) + 1)

        # Iterate in a reverse order
        for row in triangle[::-1]:
            # Enumerate returns index and the value
            for i, n in enumerate(row):
                dp[i] = n + min(dp[i], dp[i + 1])
        
        return dp[0]