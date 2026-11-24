class Solution:
    # This is basically make two array the as min difference as possible the difference is the weight
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total_sum = sum(stones)
        n = len(stones)
        self.min_diff = float('inf')
        cache = {}
        def helper(i, cur_sum):
            if i == n:
                self.min_diff = min(self.min_diff, abs(total_sum - 2*cur_sum))
                return
            if (i, cur_sum) in cache:
                return
            #take
            helper(i + 1, cur_sum + stones[i])
            #nottake
            helper(i + 1, cur_sum)
            cache[(i, cur_sum)] = 0
            return
        
        helper(0, 0)
        return self.min_diff
        