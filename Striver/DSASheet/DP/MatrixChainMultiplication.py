class Solution:
    def matrixMultiplication(self, nums):
        #your code goes here
        cache = {}
        def helper(i, j):
            if i == j:
                return 0
            if (i, j) in cache:
                return cache[(i, j)]
            
            mini = float('inf')
            for k in range(i, j):
                # Bring complete solution from left side giving us the col of left as nums[i - 1] and same for right
                ans = helper(i, k) + nums[i - 1]*nums[k]*nums[j] + helper(k + 1, j)
                mini = min(mini, ans)
            
            cache[(i, j)] = mini
            return mini

        
        return helper(1, len(nums) - 1)