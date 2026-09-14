class TrieNode:
    def __init__(self) -> None:
        self.child = {}
        self.end = False

class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()
    
    def add(self, word):
        cur = self.root
        for c in word:
            if c not in cur.child:
                cur.child[c] = TrieNode()
            cur = cur.child[c]
        
        cur.end = True
    
    def findWordWithAllPrefixes(self, word):
        cur = self.root
        for c in word:
            if not cur.child[c].end:
                return False
            cur = cur.child[c]
        
        return True

def LongestWordWithAllPrefixes(arr):
    trie = Trie()
    for word in arr:
        trie.add(word)
    
    largestWord = ""
    for word in arr:
        if trie.findWordWithAllPrefixes(word):
            largestWord = word if len(word) > len(largestWord) else largestWord
        
    return largestWord
if __name__ == '__main__':
    print(LongestWordWithAllPrefixes(['n', 'ninja', 'ni', 'nin', 'ninj', 'ninga']))