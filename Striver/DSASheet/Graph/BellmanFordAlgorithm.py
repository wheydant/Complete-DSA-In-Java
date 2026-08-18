from collections import defaultdict
from heapq import heappop, heappush

# Might fail for negative cycle
def bellman_ford_wrong(V, edges, S):
    adj = defaultdict(list)
    for s, d, w in edges:
        adj[s].append((d, w))
    
    dist = [float('inf')]*V
    dist[S] = 0
    
    pq = [(0, S)]
    
    while pq:
        temp_dist = dist.copy()
        cur_dist, cur_node = heappop(pq)
        
        for nei, w in adj[cur_node]:
            if temp_dist[nei] > cur_dist + w:
                temp_dist[nei] = cur_dist + w
                heappush(pq, (temp_dist[nei], nei))
        
        dist = temp_dist
    return dist

def bellman_ford(V, edges, S):
    
    dist = [float('inf')]*V
    dist[S] = 0
    
    # Relax all edges V - 1 times
    for _ in range(V - 1):
        updated = False
        for u, v, wt in edges:
            # if start of u is encountered
            if dist[u] != float('inf') and dist[u] + wt < dist[v]:
                dist[v] = dist[u] + wt
                updated = True
        
        if not updated:
            break
    
    for u, v, wt in edges:
        if dist[u] != float('inf') and dist[u] + wt < dist[v]:
            return[-1]

    return dist

if __name__ == "__main__":
    V = 6
    S = 0
    edges = [
        [3, 2, 6],
        [5, 3, 1],
        [0, 1, 5],
        [1, 5, -3],
        [1, 2, -2],
        [3, 4, -2],
        [2, 4, 3]
    ]

    dist = bellman_ford(V, edges, S)
    print(" ".join(map(str, dist)))