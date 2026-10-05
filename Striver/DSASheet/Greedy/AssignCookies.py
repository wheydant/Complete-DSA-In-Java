class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()

        g_i = 0
        s_i = 0

        satisfied = 0

        while g_i < len(g) and s_i < len(s):
            if g[g_i] <= s[s_i]:
                satisfied += 1
                g_i += 1
            s_i += 1

        return satisfied