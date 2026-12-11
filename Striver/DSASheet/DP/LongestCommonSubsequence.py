class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)
        # dp = [[0 for j in range(m + 1)] for i in range(n + 1)]
        dp = [0 for j in range(m + 1)]

        # maxi = 0
        for i in reversed(range(n)):
            curdp = [0 for j in range(m + 1)]
            for j in reversed((range(m))):
                # Same then check diagonal
                if text1[i] == text2[j]:
                    curdp[j] = 1 + dp[j + 1]
                # Different then max of D/R
                else:
                    curdp[j] = max(dp[j], curdp[j + 1])
                
                # maxi = max(maxi, [j])
            dp = curdp

        return dp[0]