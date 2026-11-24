class Solution:
    def isSubsetSum(self, arr, target):
        cache = {}
        def helper(i, cur_sum):
            if cur_sum == target:
                return True

            if (i, cur_sum) in cache:
                return cache[(i, cur_sum)]
            if i == len(arr):
                return False

            # Not take
            not_take = helper(i + 1, cur_sum)

            # Take
            take = helper(i + 1, cur_sum + arr[i])
            cache[(i, cur_sum)] = take or not_take
            return take or not_take

        return helper(0, 0)


print(Solution().isSubsetSum([1, 2, 7, 3], 6))