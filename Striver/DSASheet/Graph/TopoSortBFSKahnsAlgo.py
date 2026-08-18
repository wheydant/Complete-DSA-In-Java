from collections import deque


from collections import deque

def topo_sort(n, adj):
    indegree = [0] * n

    for i in range(n):
        for node in adj[i]:
            indegree[node] += 1

    q = deque()
    for i in range(n):
        if indegree[i] == 0:
            q.append(i)

    topo = []
    while q:
        cur = q.popleft()
        topo.append(cur)

        for nei in adj[cur]:
            indegree[nei] -= 1
            if indegree[nei] == 0:
                q.append(nei)

    if len(topo) != n:
        return []  # cycle exists

    return topo

if __name__ == '__main__':
    print(topo_sort(6, [[], [], [3], [1], [0, 1], [0, 2]]))