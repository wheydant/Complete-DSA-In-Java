class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        totalSum = sum(nums)
        n = len(nums)
        if totalSum % 2 != 0:
            return False
        
        target = totalSum//2
        cache = {}
        def helper(i, curSum):
            if curSum == target:
                return True
            
            if curSum > target or i == n:
                return False
            
            if (i, curSum) in cache:
                return cache[(i, curSum)]
            
            take = False
            notTake = False
            # Take
            if curSum + nums[i] <= target:
                take = helper(i + 1, curSum + nums[i])
            
            if not take:
                notTake = helper(i + 1, curSum)

            cache[(i, curSum)] = take or notTake

            return cache[(i, curSum)]
            
        return helper(0, 0)