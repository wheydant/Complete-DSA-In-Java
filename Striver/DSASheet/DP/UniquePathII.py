class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        def isNotValid(cur):
            return (
                cur[0] < 0 or cur[0] >= m
                or cur[1] < 0 or cur[1] >= n or obstacleGrid[cur[0]][cur[1]] == 1
            )
        
        dp = [[float('inf') for _ in range(n + 1)] for _ in range(m + 1)]
        
        def helper(cur):
            if isNotValid(cur):
                return 0
            if cur[0] == m - 1 and cur[1] == n - 1:
                dp[cur[0]][cur[1]] = 1
                return dp[cur[0]][cur[1]]
            
            if dp[cur[0]][cur[1]] != float('inf'):
                return dp[cur[0]][cur[1]]

            delta = [(0, 1), (1, 0)]
            count = 0

            for di, dj in delta:
                new_i = cur[0] + di
                new_j = cur[1] + dj

                if not isNotValid((new_i, new_j)):
                    count += helper((new_i, new_j))
            
            dp[cur[0]][cur[1]] = count

            return dp[cur[0]][cur[1]]
        
        return helper((0, 0))
        