from collections import defaultdict
from typing import List


class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        adj_x = defaultdict(list)
        adj_y = defaultdict(list)

        n = len(stones)
        
        for stone in stones:
            x, y = stone[0], stone[1]
            adj_x[x].append(stone)
            adj_y[y].append(stone)

        # print(adj_x)
        # print(adj_y)

        vis = set()

        clusters = 0

        def dfs(stone):
            x, y = stone[0], stone[1]
            vis.add((x, y))
            for nei in adj_x[x]:
                nei_x, nei_y = nei[0], nei[1]
                if (nei_x, nei_y) not in vis:
                    dfs(nei)
            
            for nei in adj_y[y]:
                nei_x, nei_y = nei[0], nei[1]
                if (nei_x, nei_y) not in vis:
                    dfs(nei)

        for stone in stones:
            x, y = stone[0], stone[1]
            if (x, y) not in vis:
                clusters += 1
                dfs(stone)

        return n - clusters