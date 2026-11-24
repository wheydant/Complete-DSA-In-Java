from collections import defaultdict

class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        # Tabulation
        # We use default dict instead of a matrix as we don't have to worry of going out of bound because dp[-1][-1] throws error dp[(-1, -1)] returns 0
        dp = defaultdict(int)
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c]:
                    dp[(r, c)] = 1 + min(
                        dp[(r - 1, c)],
                       dp[(r, c - 1)],
                       dp[(r - 1, c - 1)] 
                    )
                    res += dp[(r, c)]
        
        return res

        # Optimized

        dp = defaultdict(int)
        res = 0
        for r in range(ROWS):
            c_dp = defaultdict(int)
            for c in range(COLS):
                if matrix[r][c]:
                    c_dp[c] = 1 + min(
                        dp[c],
                        c_dp[c - 1],
                        dp[c - 1]
                    )
                    res += c_dp[c]
            dp = c_dp
        return res
        # Memoization
        cache = {}

        def dfs(r, c):
            if r == ROWS or c == COLS or not matrix[r][c]:
                return 0
            if (r, c) in cache:
                return cache[(r, c)]
            
            cache[(r, c)] = 1 + min(
                dfs(r + 1, c),
                dfs(r, c + 1),
                dfs(r + 1, c + 1)
            )

            return cache[(r, c)]
        
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                res += dfs(r, c)
        
        return res
        