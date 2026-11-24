class Solution:
    def frogJump(self, heights):
        n = len(heights)
        def helper(i):
            if i == n - 1:
                return 0
            
            jumpone = abs(heights[i] - heights[i + 1]) + helper(i + 1)
            
            jumptwo = float('inf')
            
            if i + 2 < n:
                jumptwo = abs(heights[i] - heights[i + 2]) + helper(i + 2)

            return min(jumpone, jumptwo)
        
        return helper(0)

print(Solution().frogJump([2, 1, 3, 5, 4]))