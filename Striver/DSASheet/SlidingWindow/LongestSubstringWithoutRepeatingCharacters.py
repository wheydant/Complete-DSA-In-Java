class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        start = 0
        end = 0
        vis = set()

        max_subs_size = -1

        subs = ''

        while end < n:
            c = s[end]
            # Move the left pointer
            if c in vis:
                while s[start] != c:
                    vis.discard(s[start])
                    start += 1
                vis.discard(c)
                start += 1
            
            if max_subs_size < end - start:
                max_subs_size = end - start
                subs = s[start:end + 1]
            
            # Move the right pointer
            vis.add(c)
            end += 1
        
        return len(subs)

if __name__ == '__main__':
    print(Solution().lengthOfLongestSubstring('abcabcbb'))
    print(Solution().lengthOfLongestSubstring('/'))