def alienOrder(words) -> str:
    
    adj = {c:set() for w in words for c in w}
    
    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        minLen = min(len(w1), len(w2))
        # Case where w1 i.e. ear comes before earing which is already declared not right
        if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
            return ""
        
        for j in range(minLen):
            if w1[j] != w2[j]:
                adj[w1[j]].add(w2[j])
                break
    
    # not exist in visit not visited, exist with a False visited once but not in this path, exist with a True currently in this path
    visit = {}
    res = []
    
    def dfs(c):
        if c in visit:
            return visit[c]
        
        visit[c] = True
        for nei in adj[c]:
            if dfs(nei):
                # Already visited node visited
                return True
        
        # Remove from current path
        visit[c] = False
        
        # Topo sort in DFS is just post-order DFS
        res.append(c)
    
    for c in adj:
        # Cycle found
        if dfs(c):
            return ""
    
    res.reverse()
    return "".join(res)

print(alienOrder(["wrt", "wrf", "er", "ett", "rftt"]))