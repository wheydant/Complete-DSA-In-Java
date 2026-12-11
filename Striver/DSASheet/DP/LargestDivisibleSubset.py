class Solution:
    def largestDivisibleSubsetMemo(self, nums: list[int]) -> list[int]:
        #We have to monitor only one end
        nums.sort()
        n = len(nums)
        cache = {}
        def helper(i, prev):
            if i == n:
                # List will be concatenated
                return []
            if (i, prev) in cache:
                return cache[(i, prev)]

            # Not Take
            res = helper(i + 1, prev)

            if nums[i] % prev == 0:
                # List can be concatenated
                take = [nums[i]] + helper(i + 1, nums[i])
                res = take if len(take) > len(res) else res

            cache[(i, prev)] = res
            return cache[(i, prev)]

        # 1 as start as it is universal divisor
        return helper(0, 1)

    def largestDivisibleSubsetOptiMemo(self, nums: list[int]) -> list[int]:
        #We have to monitor only one end
        nums.sort()
        n = len(nums)
        cache = {}
        def helper(i):
            if i == n:
                # List will be concatenated
                return []
            if i in cache:
                return cache[i]

            res = [nums[i]]
            for j in range(i + 1, n):
                if nums[j] % nums[i] == 0:
                    temp = [nums[i]] + helper(j)
                    res = temp if len(temp) > len(res) else res
            cache[i] = res
            return res
        res = []
        for i in range(n):
            temp = helper(i)
            res = temp if len(temp) > len(res) else res

        return res

    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
            #We have to monitor only one end
            nums.sort()
            n = len(nums)
            # largest subset from i is as of now nums[i]
            dp = [[i] for i in nums]
            res = []
            # Traverse from n -> 0
            for i in reversed(range(n)):
                for j in range(i + 1, n):
                    if nums[j] % nums[i] == 0:
                        temp = [nums[i]] + dp[j]
                        dp[i] = temp if len(temp) > len(dp[i]) else dp[i]
                res = dp[i] if len(dp[i]) > len(res) else res

            return res

print(Solution().largestDivisibleSubset([1, 2, 5, 15, 30]))