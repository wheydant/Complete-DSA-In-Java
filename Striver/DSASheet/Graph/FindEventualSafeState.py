from typing import List


class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        safe = {}

        def dfs(i):
            # If value of i exist in safe
            if i in safe:
                return safe[i]
            
            #Assume i as false so if we again return to this node edge case will handle it
            safe[i] = False
            for nei in graph[i]:
                if not dfs(nei):
                    #False the earlier assumed value
                    return safe[i]
            
            #After every nei is safe this node is also safe
            safe[i] = True
            return safe[i]

        # As we are doing this in order it will return in sorted order
        res = []
        for i in range(n):
            if dfs(i):
                res.append(i)
        
        return res