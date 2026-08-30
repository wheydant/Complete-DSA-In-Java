'''
Input :s = "aababbcaacc" , k = 2
Output :6
Explanation :The longest substring with at most two distinct characters is "aababb".
The length of the string 6


Input : s = "abcddefg" , k = 3
Output : 4
Explanation : The longest substring with at most three distinct characters is "bcdd".
The length of the string 4.
'''

from collections import defaultdict


def findSub(s, k):
    def helper(k):
        if k < 0: return 0
        cnt = 0
        l, cur = 0, 0
        map = defaultdict(int)
        for r in range(len(s)):
            map[s[r]] = map.get(s[r], 0) + 1
            
            while len(map) > k:
                map[s[l]] -= 1
                
                if map[s[l]] == 0:
                    map.pop(s[l])
                l+=1
            
            cur = (r - l) + 1
            cnt = max(cnt, cur)
        return cnt
    
    return helper(k)

if __name__ == '__main__':
    print(findSub('abcddefg', 3))