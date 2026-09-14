from typing import List

class MemoryExceed:
    class TrieNode:
        def __init__(self) -> None:
            self.child = {}

    class Trie:
        def __init__(self) -> None:
            self.root = MemoryExceed().TrieNode()

        def insert(self, num):
            cur = self.root
            
            for i in range(31, -1, -1):
                bit = (num >> i) & 1
                
                if bit not in cur.child:
                    cur.child[bit] = MemoryExceed().TrieNode()
                cur = cur.child[bit]

        def findXOR(self, num):
            cur = self.root
            xor = 0
            for i in range(31, -1, -1):
                bit = (num >> i) & 1
                opp = 1 - bit
                if (opp) in cur.child:
                    # XOR Found Parent 
                    xor |= 1 << i
                    cur = cur.child[opp]
                else:
                    cur = cur.child[bit]
            
            return xor

class TrieNode:
    __slots__ = ("zero", "one")
    
    def __init__(self) -> None:
        self.zero = None
        self.one = None
    
class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()
    
    def insert(self, num):
        cur = self.root
        
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            
            if bit == 0:
                if cur.zero is None:
                    cur.zero = TrieNode()
                cur = cur.zero
            else:
                if cur.one is None:
                    cur.one = TrieNode()
                cur = cur.one
    
    def findXOR(self, num):
        cur = self.root
        xor = 0
        
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            
            if bit == 0:
                if cur.one is not None:
                    xor |= 1 << i
                    cur = cur.one
                else:
                    cur = cur.zero
            else:
                if cur.zero is not None:
                    xor |= 1 << i
                    cur = cur.zero
                else:
                    cur = cur.one
        
        return xor

class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        trie = Trie()
        max_xor = 0
        for num in nums:
            trie.insert(num)
        
        for num in nums:
            max_xor = max(max_xor, trie.findXOR(num))
        
        return max_xor

if __name__ == '__main__':
    print(Solution().findMaximumXOR([3,10,5,25,2,8]))