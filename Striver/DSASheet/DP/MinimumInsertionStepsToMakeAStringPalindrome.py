class Solution:
    def minInsertions(self, s: str) -> int:
        def minCommonSub(s1, s2):
            N, M = len(s1), len(s2)

            cache = [[0]*(M + 1) for _ in range(N + 1)]

            for i in range(N):
                for j in range(M):
                    if s1[i] == s2[j]:
                        cache[i + 1][j + 1] = 1 + cache[i][j]
                    else:
                        cache[i + 1][j + 1] = max(cache[i + 1][j], cache[i][j + 1])
            
            return cache[N][M]
        
        return len(s) - minCommonSub(s, s[::-1])