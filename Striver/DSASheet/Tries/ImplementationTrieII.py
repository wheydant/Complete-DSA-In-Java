class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
        self.startWithCnt = 0
        self.endWithCnt = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, s):
        cur = self.root
        for c in s:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur.startWithCnt += 1
            cur = cur.children[c]
        
        cur.startWithCnt += 1
        cur.endWithCnt += 1
        cur.isEnd = True

    def countWordsEqualTo(self, s):
        cur = self.root
        for c in s:
            if c not in cur.children:
                return 0
            cur = cur.children[c]

        return cur.endWithCnt

    def countWordsStartingWith(self, s):
        cur = self.root
        for c in s:
            if c not in cur.children:
                return 0
            cur = cur.children[c]
        
        return cur.startWithCnt
    
    def erase(self, s):
        cur = self.root
        for c in s:
            if c not in cur.children:
                print('Error in Erasing, cannot find next item')
                return
            cur.startWithCnt -= 1
            cur = cur.children[c]
        
        cur.startWithCnt -= 1
        if cur.isEnd:
            cur.endWithCnt -= 1

# Testing the Trie class
trie = Trie()
trie.insert("apple")
trie.insert("apple")
print("Inserting strings 'apple' twice into Trie")
print("Count Words Equal to 'apple':", trie.countWordsEqualTo("apple"))
print("Count Words Starting With 'app':", trie.countWordsStartingWith("app"))
print("Erasing word 'apple' from Trie")
trie.erase("apple")
print("Count Words Equal to 'apple':", trie.countWordsEqualTo("apple"))
print("Count Words Starting With 'app':", trie.countWordsStartingWith("app"))
print("Erasing word 'apple' from Trie")
trie.erase("apple")
print("Count Words Starting With 'app':", trie.countWordsStartingWith("app"))