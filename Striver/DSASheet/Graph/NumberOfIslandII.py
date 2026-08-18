from collections import defaultdict


def no_of_island(n, m, k, A):
    # Formula to represent 2D into 1D row*m + col
    islands = 0
    vis = set()
    ans = []
    par = list(range(n*m))
    size = [1]*(n*m)
    # print(par)
    
    def isValid(row, col):
        return 0 <= row < n and 0 <= col < m
    
    def findUPar(node):
        if node != par[node]:
            par[node] = findUPar(par[node])
        
        return par[node]
    
    def unionBySize(x, y):
        x_up, y_up = findUPar(x), findUPar(y)
        
        if size[y_up] > size[x_up]:
            size[y_up] += size[x_up]
            par[x_up] = y_up
        else:
            size[x_up] += size[y_up]
            par[y_up] = x_up
    
    for row, col in A:
        if (row, col) in vis:
            ans.append(islands)
            continue
        
        vis.add((row, col))
        
        islands += 1
        
        delta = [-1, 0, 1, 0, -1]
        
        for i in range(1, 5):
            d_row = row + delta[i - 1]
            d_col = col + delta[i]
            
            if not isValid(d_row, d_col) or (d_row, d_col) not in vis:
                continue
            node_no = row * m + col
            d_node_no = d_row * m + d_col
            if findUPar(node_no) != findUPar(d_node_no):
                islands -= 1
                unionBySize(node_no, d_node_no)
        
        ans.append(islands)
    
    return ans
if __name__ == '__main__':
    print(no_of_island(4, 5, 4, [[1, 1], [0, 1], [3, 3], [3, 4]]))
    print(no_of_island(4, 5, 12, [[0,0], [0,0], [1,1], [1,0], [0,1],[0,3], [1,3], [0,4], [3,2], [2,2],[1,2],[0,2]]))