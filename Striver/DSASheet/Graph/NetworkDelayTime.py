from collections import defaultdict
import heapq
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)

        for s, d, t in times:
            adj[s].append([d, t])
        
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        vis = set()
        # Dijkstra
        pq = [(0, k)]

        while pq:
            time, cur = heapq.heappop(pq)
            
            if time > dist[cur]:
                continue

            for nei, dtime in adj[cur]:
                new_time = time + dtime
                if new_time < dist[nei]:
                    dist[nei] = new_time
                    heapq.heappush(pq, (new_time, nei))
        ans = max(dist[1:])
        return -1 if ans == float('inf') else ans

if __name__ == '__main__':
    print(Solution().networkDelayTime([[1,2,1],[2,3,2],[1,3,2]], 3, 1))