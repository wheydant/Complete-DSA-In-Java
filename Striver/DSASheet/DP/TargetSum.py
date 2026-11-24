class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        cache = {}

        def helper(i, cursum):
            if i == n:
                if cursum == target:
                    return 1
                else:
                    return 0
            
            if (i, cursum) in cache:
                return cache[(i, cursum)]
            # Add
            add = helper(i + 1, cursum + nums[i])
            # Sub
            sub = helper(i + 1, cursum - nums[i])

            cache[(i, cursum)] = add + sub

            return cache[(i, cursum)]

        return helper(0, 0)