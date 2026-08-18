import heapq
from typing import List


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        vis = set()
        minHeap = [[grid[0][0], 0, 0]] # time/height, r, c

        vis.add((0, 0))

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while minHeap:
            t, r, c = heapq.heappop(minHeap)

            if r == n - 1 and c == n - 1:
                return t
            for dr, dc in directions:
                n_r, n_c = r + dr, c + dc
                if (n_r < 0 or n_c < 0 or n_r == n or n_c == n or (n_r, n_c) in vis):
                    continue
                vis.add((n_r, n_c))
                heapq.heappush(minHeap, [max(t, grid[n_r][n_c]), n_r, n_c])