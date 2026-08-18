from collections import deque
from typing import List


class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        # 1 -> even -1 -> odd
        vis = [0]*n

        def bfs(node):
            q = deque()
            q.append([node, 1])
            vis[node] = 1
            while q:
                curNode, paint = q.popleft()
                for nei in graph[curNode]:
                    if vis[nei] == paint:
                        return False
                    #Not visited => 0
                    if vis[nei] == 0:
                        vis[nei] = paint*-1
                        q.append([nei, vis[nei]])
            
            return True

        
        for i in range(n):
            if vis[i] == 0:
                res = bfs(i)
                if not res:
                    return False
        
        return True

if __name__ == '__main__':
    print(Solution().isBipartite([[1,3],[0,2],[1,3],[0,2]]))