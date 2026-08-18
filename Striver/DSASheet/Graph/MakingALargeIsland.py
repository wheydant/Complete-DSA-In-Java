from typing import List


class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        # Traverse complete grid create union by size
        # 1 2 3 value = row * m + col
        # 4 5 6
        # Traverse again and try finding if zero join
        n = len(grid)
        par = list(range(n*n))
        size = [1]*(n*n)

        # First visit the adj node then only check sizes
        vis = set()

        def isValid(x, y):
            return 0 <= x < n and 0 <= y < n
        
        def findPar(u):
            if u != par[u]:
                par[u] = findPar(par[u])
            
            return par[u]
        

        def unionBySize(u, v):
            u_ulp = findPar(u)
            v_ulp = findPar(v)

            if size[v_ulp] > size[u_ulp]:
                size[v_ulp] += size[u_ulp]
                par[u_ulp] = v_ulp
            else:
                size[u_ulp] += size[v_ulp]
                par[v_ulp] = u_ulp
        
        for row in range(n):
            for col in range(n):
                vis.add((row, col))

                delta = [-1, 0, 1, 0, -1]

                if grid[row][col] == 0:
                    continue

                for i in range(1, 5):
                    d_row = row + delta[i - 1]
                    d_col = col + delta[i]

                    if not isValid(d_row, d_col) or (d_row, d_col) not in vis:
                        continue
                    
                    node_no = row * n + col
                    d_node_no = d_row * n + d_col

                    if findPar(node_no) != findPar(d_node_no) and grid[d_row][d_col] == 1:
                        unionBySize(node_no, d_node_no)
        # print(size)
        # print(par)

        # Join Islands
        largest_island = max(size)
        for row in range(n):
            for col in range(n):
                if grid[row][col] == 1:
                    continue
                
                par_set = set()
                cur_size = 1

                row_up = row - 1
                col_up = col

                if isValid(row_up, col_up) and grid[row_up][col_up] == 1:
                    no_up = row_up * n + col_up
                    par_set.add(findPar(no_up))

                row_down = row + 1
                col_down = col

                if isValid(row_down, col_down) and grid[row_down][col_down] == 1:
                    no_down = row_down * n + col_down
                    par_set.add(findPar(no_down))

                row_left = row
                col_left = col - 1

                if isValid(row_left, col_left) and grid[row_left][col_left] == 1:
                    no_left = row_left * n + col_left
                    par_set.add(findPar(no_left))

                row_right = row
                col_right = col + 1

                if isValid(row_right, col_right) and grid[row_right][col_right] == 1:
                    no_right = row_right * n + col_right
                    par_set.add(findPar(no_right))
                
                # print(par_set)
                
                for p in par_set:
                    cur_size += size[p]

                largest_island = max(largest_island, cur_size)


        return largest_island