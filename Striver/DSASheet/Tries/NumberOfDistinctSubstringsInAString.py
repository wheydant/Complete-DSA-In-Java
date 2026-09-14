class TriNode:
    def __init__(self) -> None:
        self.child = {}

class Trie:
    def __init__(self) -> None:
        self.root = TriNode()
    
    def add(self, word):
        cur = self.root
        cnt = 0
        for c in word:
            if c not in cur.child:
                cnt += 1
                cur.child[c] = TriNode()
            cur = cur.child[c]
        
        return cnt

def countSubstring(s):
    n = len(s)
    trie = Trie()
    substrings = 0
    for i in range(n):
        substrings += trie.add(s[i:n])
    
    return substrings

print(countSubstring('abab'))