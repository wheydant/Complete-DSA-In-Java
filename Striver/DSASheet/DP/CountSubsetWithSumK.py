class Solution:
    def perfectSum(self, arr, K):
        cache = {}
        MOD = 10**9 + 7
        def helper(i, sum):
            if i == len(arr):
                return 1 if sum == K else 0

            if (i, sum) in cache:
                return cache[(i, sum)]
            take = 0
            #Not take
            nottake = helper(i + 1, sum)
            if sum + arr[i] <= K:
                take = helper(i + 1, sum + arr[i])

            cache[(i, sum)] = (take + nottake)%MOD
            return cache[(i, sum)]
        return helper(0, 0)%MOD


print(Solution().perfectSum([2, 3, 5, 16, 8, 10], 10))