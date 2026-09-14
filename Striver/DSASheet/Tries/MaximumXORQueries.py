class TrieNode:
    __slots__ = ("zero", "one")
    def __init__(self):
        self.zero = None
        self.one = None

class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def add(self, num):
        cur = self.root
        
        for i in range(31, -1, -1):
            bit = (1 << i) & num
            if bit == 0:
                if cur.zero is not None:
                    cur = cur.zero
                else:
                    cur.zero = TrieNode()
                    cur = cur.zero
            else:
                if cur.one is not None:
                    cur = cur.one
                else:
                    cur.one = TrieNode()
                    cur = cur.one

    def findMaxXor(self, num):
        cur = self.root
        maxXor = 0
        
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            goalBit = 1 - bit
            if goalBit == 0:
                if cur.zero is not None:
                    maxXor |= 1 << i
                    cur = cur.zero
                else:
                    cur = cur.one
            else:
                if cur.one is not None:
                    maxXor |= 1 << i
                    cur = cur.one
                else:
                    cur = cur.zero
        
        return maxXor

class Solution:
    def maximizeXor(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        nums.sort()
        for i in range(len(queries)):
            query = queries[i]
            query.append(i)
        
        # print(queries)
        # print(nums)
        ans = [-1]*len(queries)
        
        queries.sort(key=lambda x:x[1])
        idx = 0
        trie = Trie()
        
        for num, min, i in queries:
            while idx < len(nums) and nums[idx] <= min:
                trie.add(nums[idx])
                idx += 1
            if idx > 0:
                ans[i] = max(ans[i], trie.findMaxXor(num))
        
        return ans

if __name__ == '__main__':
    print(Solution().maximizeXor([0,1,2,3,4], [[3,1],[1,3],[5,6]]))