import heapq
from typing import List


class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        
        minHeap = [[0, 0, 0]] # [diff, row, col]
        
        vis = set()
        
        delta = [-1, 0, 1, 0, -1]
        
        while minHeap:
            diff, r, c = heapq.heappop(minHeap)
            
            if (r, c) in vis:
                continue
            vis.add((r, c))
            
            if (r, c) == (ROWS - 1, COLS - 1):
                return diff
            
            for i in range(1, len(delta)):
                dr = r + delta[i - 1]
                dc = c + delta[i]
                
                if (dr < 0 or dc < 0 or dr >= ROWS or dc >= COLS or (dr, dc) in vis):
                    continue
                
                curDiff = abs(heights[r][c] - heights[dr][dc])
                
                heapq.heappush(minHeap, [max(curDiff, diff) , dr, dc])

if __name__ == '__main__':
    print(Solution().minimumEffortPath([[1,2,2],[3,8,2],[5,3,5]]))