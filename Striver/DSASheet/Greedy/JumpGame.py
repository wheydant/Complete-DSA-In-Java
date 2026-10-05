class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_jump = 0
        n = len(nums)
        for i in range(n):
            if i <= max_jump:
                max_jump = max(i + nums[i], max_jump)

            if max_jump >= (n - 1):
                return True
        
        return False

print(Solution().canJump([3,2,1,0,4]))