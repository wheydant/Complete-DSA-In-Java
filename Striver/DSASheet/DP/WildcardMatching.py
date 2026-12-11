class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        N, M = len(s), len(p)
        cache = [[False] * (M + 1) for _ in range(N + 1)]

        cache[N][M] = True

        # Initialize the last row in case of exhaustive s eg s = "", p = "***" 
        for j in reversed(range(M)):
            if p[j] == '*':
                cache[N][j] = cache[N][j + 1]
            else:
                break

        for i in reversed(range(N)):
            for j in reversed(range(M)):
                if s[i] == p[j] or p[j] == '?':
                    cache[i][j] = cache[i + 1][j + 1]
                elif p[j] == '*':
                    # Check next character p against cur character of s(* empty str) or next character against *
                    cache[i][j] = cache[i][j + 1] or cache[i + 1][j]
                else:
                    cache[i][j] = False
            
        return cache[0][0]