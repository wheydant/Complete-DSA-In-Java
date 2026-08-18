from collections import defaultdict
from heapq import heappop, heappush


def MST(V, edges):
    adj = defaultdict(list)
    
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    
    vis = [False]*V
    
    pq = []
    heappush(pq, (0, 0))
    
    sum = 0
    
    while pq:
        wt, cur = heappop(pq)
        
        if vis[cur]:
            continue
        
        sum += wt
        
        vis[cur] = True
        
        for nei, nei_wt in adj[cur]:
            if vis[nei]:
                continue
            heappush(pq, (nei_wt, nei))
    
    return sum

if __name__ == '__main__':
    print(MST(5, [ [0, 1, 2], [0, 3, 6], [1, 2, 3], [1, 3, 8], [1, 4, 5], [4, 2, 7]]))