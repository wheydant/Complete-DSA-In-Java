class Solution:
    def countPartitions(self, n, diff, arr):
        total_sum = sum(arr)
        n = len(arr)
        cache = {}
        MOD = 10**9 + 7
        if total_sum < diff or (total_sum - diff) % 2 != 0:
            return 0

        target = (total_sum - diff)//2
        def helper(i, cur_sum):
            if i == n:
                if cur_sum == target:
                    return 1
                return 0
            
            if (i, cur_sum) in cache:
                return cache[(i, cur_sum)]
            take = 0
            not_take = helper(i + 1, cur_sum)
            if cur_sum + arr[i] <= target:
                take = helper(i + 1, cur_sum + arr[i])
            
            cache[(i, cur_sum)] = (not_take + take) % MOD
            
            return cache[(i, cur_sum)]
        return helper(0, 0)
      