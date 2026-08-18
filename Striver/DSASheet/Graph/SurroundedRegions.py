from collections import deque
from typing import List


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        n, m = len(board), len(board[0])
        q = deque()
        # 1. Detect on the edge 'O' and add them to the queue
        # 1.1. Top and bottom
        for i in range(m):
            if board[0][i] == 'O':
                board[0][i] = 'Y'
                q.append([0, i])
            if board[n - 1][i] == 'O':
                board[n - 1][i] = 'Y'
                q.append([n - 1, i])
        
        # 1.2. Left and Right
        for i in range(1, n - 1):
            if board[i][0] == 'O':
                board[i][0] = 'Y'
                q.append([i, 0])
            if board[i][m - 1] == 'O':
                board[i][m - 1] = 'Y'
                q.append([i, m - 1])
        
        delta = [-1, 0, 1, 0, -1]
        # 2. Perform BFS over all this 'O' mark them Y
        while q:
            cur_i, cur_j = q.popleft()
            for i in range(4):
                next_i, next_j = cur_i + delta[i], cur_j + delta[i + 1]
                if 0 <= next_i < n and 0 <= next_j < m and board[next_i][next_j] == 'O':
                    board[next_i][next_j] = 'Y'
                    q.append([next_i, next_j])
        
        # 3. Traverse entire board to mark Y -> O and everything else to X
        for i in range(n):
            for j in range(m):
                if board[i][j] == 'Y':
                    board[i][j] = 'O'
                else:
                    board[i][j] = 'X'
        
if __name__ == '__main__':
    board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    Solution().solve(board=board)
    print(board)