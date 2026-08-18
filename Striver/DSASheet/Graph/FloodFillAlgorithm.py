class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        n = len(image)
        m = len(image[0])
        vis = [[False for _ in range(m)] for _ in range(n)]
        def dfs(image, i, j):
            initial_color = image[i][j]
            vis[i][j] = True
            image[i][j] = color
            delta = [-1, 0, 1, 0, -1]

            for d in range(1, len(delta)):
                delta_x = i + delta[d - 1]
                delta_y = j + delta[d]

                if 0 <= delta_x < n and 0 <= delta_y < m and not vis[delta_x][delta_y] and image[delta_x][delta_y] == initial_color:
                    dfs(image, delta_x, delta_y)
                    
        dfs(image, sr, sc)
        return image
    
if __name__ == '__main__':
    print(Solution().floodFill([[0, 0, 0], [0, 0, 0]],0, 0, 0))