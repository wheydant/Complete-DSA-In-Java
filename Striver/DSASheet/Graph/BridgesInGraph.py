class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        dt = [0]*n
        low = [0]*n
        self.time = 0
        vis = set()
        ans = []

        graph = defaultdict(list)
        for src, trg in connections:
            graph[src].append(trg)
            graph[trg].append(src)

        def dfs(cur, par):
            self.time += 1
            vis.add(cur)
            dt[cur] = low[cur] = self.time

            for nei in graph[cur]:
                if nei not in vis:
                    dfs(nei, cur)
                    #Lowest amongst neigbhors to be common low
                    low[cur] = min(low[cur], low[nei])
                    if low[nei] > dt[cur]:
                        # Nei Traveled DFS but didn't find anything less than current time i.e. its a critical bridge
                        ans.append([cur, nei])
                elif nei != par:
                    # If we encounter a nei which is already visited signifies we can visit current node from that route as well thus updating the low
                    low[cur] = min(low[cur], dt[nei])
        
        dfs(0, -1)

        return ans