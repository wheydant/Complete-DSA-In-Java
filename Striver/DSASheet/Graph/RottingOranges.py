from typing import List


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        
        vis = [[-1 for _ in range(col)] for _ in range(row)]

        def dfs(i, j, row, col, grid, time_counter):
            vis[i][j] = min(vis[i][j], time_counter) if vis[i][j] != -1 else time_counter
            de = [-1, 0, 1, 0, -1]
            for d in range(len(de) - 1):
                di = i + de[d]
                dj = j + de[d + 1]
                if 0 <= di < row and 0 <= dj < col and grid[di][dj] == 1 and (vis[di][dj] == -1 or vis[di][dj] > (time_counter + 1)):
                    dfs(di, dj, row, col, grid, time_counter + 1)
            
        
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 2 and vis[i][j] == -1:
                    dfs(i, j, row, col, grid, 0)
        
        max_time = 0
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1 and vis[i][j] == -1:
                    return -1
                
                max_time = max(max_time, vis[i][j])

        return max_time

if __name__ == '__main__':
    print(Solution().orangesRotting([[2,1,1],[1,1,1],[0,1,2]]))
    print(Solution().orangesRotting([[2,1,1], [0,1,1], [1,0,1]]))
    print(Solution().orangesRotting([[1,0,2], [0,2,1], [1,0,1]]))