class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        isPali = [[False] * n for _ in range(n)]

        # Precompute palindromes
        for i in reversed(range(n)):
            for j in range(i, n):
                if s[i] == s[j]:
                    if j - i <= 2:
                        isPali[i][j] = True
                    else:
                        isPali[i][j] = isPali[i + 1][j - 1]
        cache = {}

        def dfs(i):
            if i == n:
                return 0
            
            if i in cache:
                return cache[i]
            
            mini = float('inf')
            
            for j in range(i, len(s)):
                if isPali[i][j]:
                    cuts = 1 + dfs(j + 1)
                    mini = min(mini, cuts)
            
            cache[i] = mini
            return mini

        return dfs(0) - 1
           