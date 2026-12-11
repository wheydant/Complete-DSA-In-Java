class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        N, M = len(word1), len(word2)
        def minComSub(s1, s2):
            cache = [0]*(M + 1)

            for i in reversed(range(N)):
                curCache = [0]*(M + 1)
                for j in reversed(range(M)):
                    if s1[i] == s2[j]:
                        curCache[j] = 1 + cache[j + 1]
                    else:
                        curCache[j] = max(cache[j], curCache[j + 1])
                
                cache = curCache
            
            return cache[0]

        commonSub = minComSub(word1, word2)

        return N + M - 2*commonSub