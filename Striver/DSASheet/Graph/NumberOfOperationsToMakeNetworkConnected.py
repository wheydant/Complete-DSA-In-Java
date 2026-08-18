from collections import defaultdict, deque
from heapq import heappop, heappush
from typing import List


class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        par = list(range(n))
        size = [1]*n
        
        extra_nodes = 0
        
        def ultpar(node):
            if par[node] != node:
                par[node] = ultpar(par[node])
            
            return par[node]
        
        for u, v in connections:
            ulp_u = ultpar(u)
            ulp_v = ultpar(v)
            if ulp_u == ulp_v:
                extra_nodes += 1
                continue
            if size[ulp_v] > size[ulp_u]:
                size[ulp_v] += size[ulp_u]
                par[ulp_u] = ulp_v
            else:
                size[ulp_u] += size[ulp_v]
                par[ulp_v] = ulp_u
        
        # ult_parents = list(set(par))
        
        # Again Relax the edges once
        clusters = len({ultpar(i) for i in range(n)})
        
        return (clusters - 1) if clusters - 1 <= extra_nodes else -1

if __name__  == '__main__':
    print(Solution().makeConnected(11, [[1,4],[0,3],[1,3],[3,7],[2,7],[0,1],[2,4],[3,6],[5,6],[6,7],[4,7],[0,7],[5,7]])) # 3