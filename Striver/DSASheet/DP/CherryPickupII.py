class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        # Tabulation

        dp = [[0] * COLS for _ in range(COLS)]

        # Going top to bottom
        for r in reversed(range(ROWS)):
            cur_dp = [[0] * COLS for _ in range(COLS)]
            # Logically speaking robots should not cross each other
            for c1 in range(COLS - 1):
                for c2 in range(c1 + 1, COLS):
                    max_cherries = 0
                    # As we have already made sure it won't cross no need to check edge case of same position
                    cherries = grid[r][c1] + grid[r][c2]
                    # Fancy way of combing two fixed array loops
                    for c1_d, c2_d in product([-1, 0, 1], [-1, 0, 1]):
                        nc1, nc2 = c1 + c1_d, c2 + c2_d
                        # nc2 won't go less then 0 and nc1 won't reach COLS, even if they are equal we initialized with 0 so no cherries will be calculated
                        if nc1 < 0 or nc2 == COLS:
                            continue
                        max_cherries = max(
                            max_cherries,
                            cherries + dp[nc1][nc2]
                        )
                    cur_dp[c1][c2] = max_cherries
            dp = cur_dp
        return dp[0][COLS - 1]

        # Memoization
        cache = {}

        def dfs(r, c1, c2):
            if (r, c1, c2) in cache:
                return cache[(r, c1, c2)]
            if c1 == c2 or min(c1, c2) < 0 or max(c1, c2) == COLS:
                return 0
            if r == ROWS - 1:
                return grid[r][c1] + grid[r][c2]
            
            res = 0
            for c1_d in [-1, 0, 1]:
                for c2_d in [-1, 0, 1]:
                    res = max(
                        res,
                        dfs(r + 1, c1 + c1_d, c2 + c2_d)
                    )
            
            cache[(r, c1, c2)] = res + grid[r][c1] + grid[r][c2]
            return cache[(r, c1, c2)]
        return dfs(0, 0, COLS - 1)
        