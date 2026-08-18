class Solution:
    def __init__(self):
        self.timer = 0

    def articulationPoints(self, n, adj):
        tin = [0]*n
        mini = [0]*n
        
        vis = set()
        ans = set()
        
        def dfs(cur, par):
            tin[cur] = mini[cur] = self.timer
            self.timer += 1
            child = 0
            
            for nei in adj[cur]:
                if nei not in vis:
                    vis.add(nei)
                    child += 1
                    dfs(nei, cur)
                    
                    mini[cur] = min(mini[nei], mini[cur])
                    
                    if mini[nei] >= tin[cur] and par != -1:
                        ans.add(cur)
                    if par == -1 and child > 1:
                        ans.add(cur)
                if nei != par:
                    mini[cur] = min(mini[cur], tin[nei])
        vis.add(0)
        dfs(0, -1)
        return ans


if __name__ == "__main__":
    n = 7
    edges = [
        [0, 1], [0, 2], [0, 3], [2, 3], [2, 4], [2, 5], [4, 6], [5, 6]
    ]

    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    sol = Solution()
    res = sol.articulationPoints(n, adj)
    print(" ".join(map(str, res)))
