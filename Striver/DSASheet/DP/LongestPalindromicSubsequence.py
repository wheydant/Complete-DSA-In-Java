class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        def longestCommonSubsequence(s1, s2):
            N, M = len(s1), len(s2)

            dp = [[0] * (M + 1) for _ in range(N + 1)]

            #Reversed logic is reversed
            for i in range(N):
                for j in range(M):
                    if s1[i] == s2[j]:
                        dp[i + 1][j + 1] = 1 + dp[i][j]
                    else:
                        dp[i + 1][j + 1] = max(dp[i][j + 1], dp[i + 1][j])
            
            return dp[N][M]
        return longestCommonSubsequence(s, s[::-1])
        cache = {}
        def dfs(i, j):
            if i < 0 or j == len(s):
                return 0
            
            if (i, j) in cache:
                return cache[(i, j)]
            
            if s[i] == s[j]:
                length = 1 if i == j else 2
                cache[(i, j)] = length + dfs(i - 1, j + 1)
            else:
                cache[(i, j)] = max(dfs(i - 1, j), dfs(i, j + 1))

            return cache[(i, j)]

        for i in range(len(s)):
            # Odd Length
            dfs(i, i)
            # Even length
            dfs(i, i + 1)
        
        return cache[(i, j)]