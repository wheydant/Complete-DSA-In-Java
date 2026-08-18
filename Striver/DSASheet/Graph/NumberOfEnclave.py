class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        q = deque()
        # 1. Detect on the edge 'O' and add them to the queue
        # 1.1. Top and bottom
        for i in range(m):
            if grid[0][i] == 1:
                grid[0][i] = 2
                q.append([0, i])
            if grid[n - 1][i] == 1:
                grid[n - 1][i] = 2
                q.append([n - 1, i])
        
        # 1.2. Left and Right
        for i in range(1, n - 1):
            if grid[i][0] == 1:
                grid[i][0] = 2
                q.append([i, 0])
            if grid[i][m - 1] == 1:
                grid[i][m - 1] = 2
                q.append([i, m - 1])
        
        delta = [-1, 0, 1, 0, -1]
        # 2. Perform BFS over all this 'O' mark them Y
        while q:
            cur_i, cur_j = q.popleft()
            for i in range(4):
                next_i, next_j = cur_i + delta[i], cur_j + delta[i + 1]
                if 0 <= next_i < n and 0 <= next_j < m and grid[next_i][next_j] == 1:
                    grid[next_i][next_j] = 2
                    q.append([next_i, next_j])
        
        # 3. Traverse entire board to mark Y -> O and everything else to X
        cnt_enclave = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    cnt_enclave += 1
        

        return cnt_enclave
        