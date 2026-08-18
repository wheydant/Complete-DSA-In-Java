class Solution:
    # Function to find the shortest distance 
    # between every pair of vertices.
    def shortest_distance(self, matrix):
        
        # Getting the number of nodes
        n = len(matrix)
        
        # For each intermediate node k
        for k in range(n):
            
            # Check for every (i, j) pair of nodes
            for i in range(n):
                for j in range(n):
                    
                    # If k is not an intermediate 
                    # node, skip the iteration
                    if matrix[i][k] == -1 or matrix[k][j] == -1:
                        continue
                    
                    # If weight have been initialized to inf this condition won't be necessary
                    # If no direct edge from 
                    # i to v is present
                    if matrix[i][j] == -1:
                        
                        # Update the distance
                        matrix[i][j] = matrix[i][k] + matrix[k][j]
                    
                    # Else update the distance to 
                    # minimum of both paths
                    else:
                        matrix[i][j] = min(matrix[i][j], matrix[i][k] + matrix[k][j])

# Example usage
matrix = [
    [0, 2, -1, -1],
    [1, 0, 3, -1],
    [-1, -1, 0, -1],
    [3, 5, 4, 0]
]

# Creating an instance of 
# Solution class
sol = Solution()

# Function to find the shortest distance 
# between every pair of vertices.
sol.shortest_distance(matrix)

# Output
print("The shortest distance matrix is:")
for row in matrix:
    print(" ".join(map(str, row)))
