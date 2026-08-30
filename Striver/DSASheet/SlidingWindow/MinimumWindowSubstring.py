from collections import defaultdict


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l, satisfied = 0, 0

        goal_map = defaultdict(int)
        cur_map = defaultdict(int)
        min_window = ""

        for c in t:
            goal_map[c] += 1
        
        for r in range(len(s)):
            cur_map[s[r]] += 1

            if s[r] in goal_map and cur_map[s[r]] == goal_map[s[r]]:
                satisfied += 1
            
            while satisfied == len(goal_map):
                window_len = r - l + 1

                if not min_window or window_len < len(min_window):
                    min_window = s[l:r + 1]
                
                if s[l] in goal_map and cur_map[s[l]] == goal_map[s[l]]:
                    satisfied -= 1
                
                cur_map[s[l]] -= 1

                l += 1

        return min_window 