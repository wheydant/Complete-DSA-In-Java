class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n = len(matrix)
        m = len(matrix[0])

        dp = [[float('inf') for _ in range(m + 1)] for _ in range(n + 1)]

        def isValid(cur):
            return 0 <= cur[0] < n and 0 <= cur[1] < m

        def helper(cur):
            if not isValid(cur):
                return float('inf')
            if cur[0] == n - 1:
                dp[cur[0]][cur[1]] = matrix[cur[0]][cur[1]]
                return dp[cur[0]][cur[1]]
            
            if dp[cur[0]][cur[1]] != float('inf'):
                return dp[cur[0]][cur[1]]
            
            delta = [(1, -1), (1, 0), (1, 1)]

            local_mini = float('inf')
            for x, y in delta:
                new_x = cur[0] + x
                new_y = cur[1] + y

                new_cor = (new_x, new_y)

                if isValid(new_cor):
                    local_mini = min(local_mini, helper(new_cor))
            
            dp[cur[0]][cur[1]] = matrix[cur[0]][cur[1]] + local_mini
            
            return dp[cur[0]][cur[1]]
                    

            
        mini = float('inf')

        for i in range(m):
            mini = min(mini, helper((0, i)))
        
        return mini