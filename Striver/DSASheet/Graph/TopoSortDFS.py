from collections import deque


from collections import deque

def topo_sort(n, adj):
    # We will push nodes while returning call
    stack = []
    vis = [False]*n
    
    def dfs(node):
        vis[node] = True
        for nei in adj[node]:
            if not vis[nei]:
                dfs(nei)
        stack.append(node)
    
    for i in range(n):
        if not vis[i]:
            dfs(i)

    return stack

if __name__ == '__main__':
    print(topo_sort(6, [[], [], [3], [1], [0, 1], [0, 2]]))