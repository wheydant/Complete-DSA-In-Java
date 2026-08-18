from collections import deque
from typing import List


class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        n = len(mat)
        m = len(mat[0])

        dis_from_0 = [[-1 for _ in range(m)] for _ in range(n)]

        def bfs(i, j, time):
            pq = deque()
            pq.append([i, j])
            cur_time = time

            while pq:
                for _ in range(len(pq)):
                    cur_i, cur_j = pq.popleft()
                    delta = [-1, 0, 1, 0, -1]
                    cur_time += 1
                    for k in range(1, len(delta)):
                        next_i = cur_i + delta[k - 1]
                        next_j = cur_j + delta[k]
                        if 0 <= next_i < n and 0 <= next_j < m:
                            if dis_from_0[next_i][next_j] != -1:
                                dis_from_0[cur_i][cur_j] = dis_from_0[next_i][next_j] + cur_time if dis_from_0[cur_i][cur_j] == -1 else min(dis_from_0[next_i][next_j] + cur_time, dis_from_0[cur_i][cur_j])
                            else:
                                pq.append([next_i, next_j])
        
        for i in range(n):
            for j in range(m):
                if mat[i][j] == 0:
                    dis_from_0[i][j] = 0

    
        for i in range(n):
            for j in range(m):
                if mat[i][j] == 1:
                    bfs(i, j, 0)

        
        return dis_from_0

    def updateMatrixCorrect(self, mat: List[List[int]]) -> List[List[int]]:
        n, m = len(mat), len(mat[0])
        dist = [[-1]*m for _ in range(n)]
        q = deque()
        
        # Push all 0 into the queue
        for i in range(n):
            for j in range(m):
                if mat[i][j] == 0:
                    dist[i][j] = 0
                    q.append((i, j))
        
        
        directions = [-1, 0, 1, 0, -1]
        
        while q:
            i, j = q.popleft()
            
            for delta in range(1, len(directions)):
                di = directions[delta - 1]
                dj = directions[delta]
                
                ni, nj = i + di, j + dj
                
                # We start from 0 so no min the first dist[ni][nj] we will get will be minimum only
                if 0 <= ni < n and 0 <= nj < m and dist[ni][nj] == -1:
                    dist[ni][nj] = dist[i][j] + 1
                    q.append((ni, nj))
        
        return dist


if __name__ == '__main__':
    print(Solution().updateMatrix([[0,0,0],[0,1,0],[1,1,1]]))