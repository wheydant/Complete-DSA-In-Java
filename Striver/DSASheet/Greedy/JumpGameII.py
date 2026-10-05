class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        min_jump = [float('inf')]*n
        max_jump = 0
        min_jump[0] = 0

        for i in range(n):
            while i + nums[i] > max_jump:
                max_jump += 1
                if max_jump < n:
                    min_jump[max_jump] = min_jump[i] + 1
                else:
                    return min_jump[-1]
            
            if max_jump >= n - 1:
                return min_jump[-1]
        
        return -1