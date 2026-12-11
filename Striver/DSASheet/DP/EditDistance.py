class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        N, M = len(word1), len(word2)
        cache = [[float('inf')] * (M + 1) for i in range(N + 1)]

        for j in range(M + 1):
            cache[N][j] = M - j
        
        for i in range(N + 1):
            cache[i][M] = N - i
        
        for i in reversed(range(N)):
            for j in reversed(range(M)):
                if word1[i] == word2[j]:
                    cache[i][j] = cache[i + 1][j + 1]
                else:
                    insert = 1 + cache[i][j + 1]
                    delete = 1 + cache[i + 1][j]
                    replace = 1 + cache[i + 1][j + 1]

                    cache[i][j] = min(insert, min(delete, replace))

        return cache[0][0]