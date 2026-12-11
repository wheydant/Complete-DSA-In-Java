class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n = len(nums)

        cache = {}

        def helper(i):
            if i in cache:
                return cache[i]
            
            max_len = 1
            count = 1

            for j in range(i):
                if nums[j] < nums[i]:
                    cur_len, cur_count = helper(j)

                    if cur_len + 1 > max_len:
                        max_len = cur_len + 1
                        count = cur_count
                    
                    elif cur_len + 1 == max_len:
                        count += cur_count
                
            cache[i] = (max_len, count)
            return cache[i]
        maxi = 0
        ans = 0

        for i in range(n):
            length, count = helper(i)

            if length > maxi:
                maxi = length
                ans = count
            elif length == maxi:
                ans += count
        
        return ans