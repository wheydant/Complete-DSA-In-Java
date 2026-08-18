from collections import defaultdict, deque


def shortestPath(n, edges, src):
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    
    dist = [-1]*n
    dist[src] = 0
    
    q = deque()
    q.append(src)
    
    while q:
        node = q.popleft()
        
        for nei in adj[node]:
            if dist[nei] == -1:
                dist[nei] = dist[node] + 1
                q.append(nei)
    
    '''
    def dfs(node, steps):
        if steps > dist[node] and dist[node] != -1:
            return
        dist[node] = steps
        for nei in adj[node]:
            dfs(nei, steps + 1)
    
    dfs(src, 0)
    '''
    return dist

print(shortestPath(8, [[1,0],[2,1],[0,3],[3,7],[3,4],[7,4],[7,6],[4,5],[4,6],[6,5]], 0))