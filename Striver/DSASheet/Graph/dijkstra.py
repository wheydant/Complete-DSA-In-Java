import heapq

class Solution:

    # Function to find the shortest distance of all the vertices from the source vertex S
    def dijkstra(self, V, adj, S):
        INF = 9999999999
        pq = []
        
        dis = [INF]*V
        dis[S] = 0
        
        heapq.heappush(pq, [dis[S], S])
        
        while pq:
            _, cur = heapq.heappop(pq)
            
            for nei, wt in adj[cur]:
                if dis[cur] + wt < dis[nei]:
                    # Even though a nei already exist in the group new will be added with shorter length
                    dis[nei] = dis[cur] + wt
                    heapq.heappush(pq, [dis[nei], nei])
        
        return dis

# Driver code
if __name__ == "__main__":
    # Number of vertices and edges
    V = 3
    E = 3
    S = 2

    # Create adjacency list to represent the graph
    adj = [[] for _ in range(V)]

    # Add edges to the graph
    adj[0].append((1, 1))
    adj[0].append((2, 6))
    adj[1].append((2, 3))
    adj[1].append((0, 1))
    adj[2].append((1, 3))
    adj[2].append((0, 6))

    # Create an instance of the Solution class
    obj = Solution()
    # Call dijkstra function and store the result
    res = obj.dijkstra(V, adj, S)

    # Output the shortest distance from source to all nodes
    print(" ".join(map(str, res)))
