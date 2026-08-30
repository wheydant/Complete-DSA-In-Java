from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        start = 0
        end = 0
        n = len(nums)
        max_ones = 0
        temp_k = k
        while end < n:
            # Include nums[end] in the window
            if nums[end] == 0:
                temp_k -= 1
            
            # Too many zeros -> shrink left
            while temp_k < 0:
                if nums[start] == 0:
                    temp_k += 1
                start += 1
            
            #Current window length
            max_ones = max(end - start + 1, max_ones)
            
            end += 1
        return max_ones
if __name__ == '__main__':
    # print(Solution().longestOnes([1,1,1,0,0,0,1,1,1,1,0], 2))
    print(Solution().longestOnes([0,0,1,1,1,0,0], 0))