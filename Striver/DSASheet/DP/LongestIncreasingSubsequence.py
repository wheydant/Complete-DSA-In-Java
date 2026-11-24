class Solution:
    # What is the longest increasing subsequence starting from index i, given the last selected value?
    def lengthOfLISMLE(self, nums: list[int]) -> int:
        n = len(nums)
        cache = {}
        def helper(i, lastSmallest):
            if i == n:
                return 0
            take = 0
            
            if (i, lastSmallest) in cache:
                return cache[(i, lastSmallest)]
            if nums[i] > lastSmallest:
                take = 1 + helper(i + 1, nums[i])

            nottake = helper(i + 1, lastSmallest)
            cache[(i, lastSmallest)] = max(take, nottake)
            return max(take, nottake)
        
        return helper(0, float('-inf'))
    # What is the longest increasing subsequence starting from index i, and taking it as first?
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        cache = {}
        def helper(i):
            if i in cache:
                return cache[i]

            maxi = 1

            for j in range(i + 1, n):
                if nums[j] > nums[i]:
                    maxi = max(maxi, 1 + helper(j))
            cache[i] = maxi

            return maxi

        maxLIS = 0
        for i in range(n):
            maxLIS = max(maxLIS, helper(i))
        
        return maxLIS

print(Solution().lengthOfLIS([10,9,2,5,3,7,101,18]))