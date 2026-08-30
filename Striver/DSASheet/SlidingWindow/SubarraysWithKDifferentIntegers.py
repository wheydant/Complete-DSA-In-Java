from collections import defaultdict
from typing import List


class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        def helper(x):
            if x < 0:
                return 0
            cnt = 0
            l = 0
            map = defaultdict(int)

            for r in range(len(nums)):
                map[nums[r]] = map.get(nums[r], 0) + 1

                while len(map) > x:
                    map[nums[l]] -= 1

                    if map.get(nums[l]) == 0:
                        map.pop(nums[l])
                    
                    l += 1
                
                cnt += (r - l + 1)

            return cnt
        return helper(k) - helper(k - 1)
    
if __name__ == '__main__':
    print(Solution().subarraysWithKDistinct([1,2,1,2,3], 2))