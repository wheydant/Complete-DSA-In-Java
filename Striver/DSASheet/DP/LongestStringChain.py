class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        words = sorted(words, key=len)
        n = len(words)
        cache = {}
        def helper(i):
            if i == n:
                return 0
            
            if i in cache:
                return cache[i]
            
            take = 1
            base = words[i]
            l = len(base)
            #Not Take is not needed as we are check for each next value
            for j in range(i + 1, n):
                cur = words[j]
                m = len(cur)

                if m - 1 != l:
                    continue

                x, y = 0, 0
                while x < l and y < m:
                    if base[x] == cur[y]:
                        x += 1
                    y += 1
                    
                if x == l:
                    take = max(take, 1 + helper(j))
            
            cache[i] = take
            return take
        maxi = 0
        for i in range(n):
            maxi = max(maxi, helper(i))
        
        return maxi