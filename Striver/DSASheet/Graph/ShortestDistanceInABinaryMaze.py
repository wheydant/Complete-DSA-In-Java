from collections import deque
from typing import List


class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)

        if grid[0][0] or grid[n - 1][n - 1]:
            return -1

        dq = deque()

        vis = [[False]*n for _ in range(n)]

        print(vis)

        delta = [
            (-1, -1), (0, -1), (1, -1),
            (-1, 0), (1, 0),
            (-1, 1), (0, 1), (1, 1)
        ]

        def check(i, j):
            return 0 <= i < n and 0 <= j < n
        
        dq.append([0, 0])
        vis[0][0] = True
        dis = 0

        while dq:
            m = len(dq)
            dis += 1
            for _ in range(m):
                x, y = dq.popleft()
                if x == n - 1 and y == n - 1:
                    return dis
                
                for dx, dy in delta:
                    newx = x + dx
                    newy = y + dy

                    if check(newx, newy) and not grid[newx][newy] and not vis[newx][newy]:
                        dq.append([newx, newy])
                        vis[newx][newy] = True

        return -1

if __name__ == '__main__':
    print(Solution().shortestPathBinaryMatrix([[0,1],[1,0]])) #2
    print(Solution().shortestPathBinaryMatrix([[0,0,0],[1,1,0],[1,1,0]])) #4