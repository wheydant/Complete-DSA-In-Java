class Solution:
    def maxNumOfSubstrings(self, s: str) -> List[str]:
        n = len(s)
        # First and Last Occurance
        first = [n] * 26
        last = [-1] * 26
        exists = [False] * 26

        for i, ch in enumerate(s):
            x = ord(ch) - ord('a')
            first[x] = min(first[x], i)
            last[x] = max(last[x], i)
            exists[x] = True
        
        # Build Graph
        graph = [[] for _ in range(26)]

        for a in range(26):
            if not exists[a]:
                continue
            
            for i in range(first[a], last[a] + 1):
                # Traverse all the chars in s[i] from first[a] to last[a]
                b = ord(s[i]) - ord('a')

                if b not in graph[a]:
                    graph[a].append(b)
        
        # Kosaraju - First DFS
        visited = [False] * 26
        stack = []

        def dfs1(node):
            visited[node] = True

            for nei in graph[node]:
                if not visited[nei]:
                    dfs1(nei)
            
            #Add after visiting in 1st DFS
            stack.append(node)
        
        for i in range(26):
            if exists[i] and not visited[i]:
                dfs1(i)
        
        # Create reverse Graph
        rev_graph = [[] for _ in range(26)]

        for u in range(26):
            for v in graph[u]:
                rev_graph[v].append(u)
        
        # Kosaraju 2nd DFS
        component = [-1] * 26
        component_id = 0

        def dfs2(node):
            component[node] = component_id

            for nei in rev_graph[node]:
                if component[nei] == -1:
                    dfs2(nei)
        
        # Each DFS2 is finding SCC
        while stack:
            node = stack.pop()

            if component[node] == -1:
                dfs2(node)
                component_id += 1
        
        # Find out out-degree of every SSC
        out_degree = [0] * component_id

        for u in range(26):
            if not exists[u]:
                continue
            
            for v in graph[u]:
                cu = component[u]
                cv = component[v]

                if cu != cv:
                    out_degree[cu] += 1
        
        # Every SCC with outdegree 0 is a candidate
        result = []

        for cid in range(component_id):
            if out_degree[cid] != 0:
                continue
            
            left = n
            right = -1

            for ch in range(26):
                # Club all the characters sharing same cid
                if component[ch] == cid:
                    left = min(left, first[ch])
                    right = max(right, last[ch])
            
            result.append(s[left:right + 1])
        
        return result