# Import required modules
from collections import defaultdict, deque

# Define the Solution class
class Solution:
    # Function to find shortest path from source (node 0)
    def shortestPathBrute(self, N, M, edges):
        dis = [9999]*N
        
        adj = defaultdict(list)
        
        for u,v,w in edges:
            adj[u].append([v, w])
        dis[0] = 0
        
        def dfs(node, curDis):
            if dis[node] > curDis:
                dis[node] = curDis
            
            for nei, wt in adj[node]:
                dfs(nei, wt + curDis)
        
        dfs(0, 0)
        return dis
    
    def shortestPath(self, N, M, edges):
        INF = 99999
        vis = [False]*N
        
        adj = defaultdict(list)
        
        for u, v, w in edges:
            adj[u].append([v, w])
        
        stack = []
        
        def topoSort(node):
            vis[node] = True
            
            for nei, _ in adj[node]:
                if not vis[nei]:
                    topoSort(nei)
            
            stack.append(node)
            
        for i in range(N):
            if not vis[i]:
                topoSort(i)
        
        dis = [INF]*N
        
        dis[0] = 0
        
        while stack:
            cur = stack.pop()
            
            if dis[cur] != INF:
                for nei, wt in adj[cur]:
                    if dis[cur] + wt < dis[nei]:
                        dis[nei] = dis[cur] + wt
        
        return dis
    
if __name__ == "__main__":

    # Number of nodes and edges
    N = 6
    M = 7

    # List of edges with weights
    edges = [
        [0,1,2],[0,4,1],[4,5,4],
        [4,2,2],[1,2,3],[2,3,6],[5,3,1]
    ]

    # Create object of Solution class
    obj = Solution()

    # Call the function and store the result
    result = obj.shortestPath(N, M, edges)

    # Print the result
    print(' '.join(map(str, result)))