from typing import List


class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        # Floyd Warshall
        dist = [[float('inf') for _ in range(n)] for _ in range(n)]
        print(dist)
        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w
            print(dist)
        
        for i in range(n):
            dist[i][i] = 0
        
        print(dist)

        # Middle stop point
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] == float('inf') or dist[j][k] == float('inf'):
                        continue
                    dist[i][j] = min(dist[i][j] ,dist[i][k] + dist[k][j])

        min_connectivity = float('inf')
        least_neighbor = -1
        '''
        for i in range(n):
            reachable = len([mat[i][j] for j in range(n) if i != j and mat[i][j] <= threshold])
            if reachable <= numCities:
                res = i
                numCities = reachable
        '''
        for i in range(n):
            cur_count = 0
            for j in range(n):
                if dist[i][j] <= distanceThreshold:
                    cur_count += 1
            
            if cur_count <= min_connectivity:
                min_connectivity = cur_count
                least_neighbor = i


        return least_neighbor

if __name__ == '__main__':
    print(Solution().findTheCity(5, [[0,1,2],[0,4,8],[1,2,3],[1,4,2],[2,3,1],[3,4,1]], 2))