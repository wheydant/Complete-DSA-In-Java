from typing import List


class Solution:
    # Less than equal to
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        def helper(x):
            if x < 0:
                return 0
            res = 0
            l, cur_odd = 0, 0

            for r in range(len(nums)):
                if nums[r] & 1:
                    cur_odd += 1
                
                while cur_odd > x:
                    if nums[l] & 1:
                        cur_odd -= 1
                    l += 1
                
                res += (r - l + 1)
            return res
        
        return helper(k) - helper(k - 1)


if __name__ == '__main__':
    print(Solution().numberOfSubarrays([45627,50891,94884,11286,35337,46414,62029,20247,72789,89158,54203,79628,25920,16832,47469,80909], 1)) # Expected 28