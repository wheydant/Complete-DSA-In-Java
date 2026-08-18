from collections import deque
import string
from typing import List


class Solution:
    def ladderLengthWrong(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        hashmap = {}
        n = len(beginWord)
        isEndWord = False
        for word in wordList:
            if word == endWord:
                isEndWord = True
            for i in range(n):
                curMap = hashmap.get(i, {})
                curList = curMap.get(word[i], [])
                curList.append(word)
                curMap[word[i]] = curList
                hashmap[i] = curMap
        # print(hashmap)


        if not isEndWord:
            return 0

        vis = {}

        q = deque()
        q.append(beginWord)
        words = 0

        def compare(s1, s2):
            dif = 0
            for i in range(n):
                if s1[i] != s2[i]:
                    dif += 1
                
                if dif > 1:
                    return False
            
            return dif == 1

        while q:
            words += 1
            m = len(q)
            for i in range(m):
                curWord = q.popleft()
                if curWord == endWord:
                    return words
                curVis = {}
                for j in range(n):
                    curMap = hashmap.get(j)
                    if curMap:
                        for letter in string.ascii_lowercase:
                            if letter == curWord[j]:
                                continue
                            curList = curMap.get(letter, [])
                            if curList:
                                for listWord in curList:
                                    if compare(listWord, curWord) and not vis.get(listWord, False):
                                        q.append(listWord)
                                        vis[listWord] = True
        
        return 0

    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        q = deque([(beginWord, 1)])
        visited = set([beginWord])
        n = len(beginWord)

        while q:
            word, steps = q.popleft()

            if word == endWord:
                return steps

            word_list = list(word)
            for i in range(n):
                original = word_list[i]

                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == original:
                        continue

                    word_list[i] = c
                    new_word = "".join(word_list)

                    if new_word in wordSet and new_word not in visited:
                        visited.add(new_word)
                        q.append((new_word, steps + 1))

                word_list[i] = original

        return 0
if __name__ == '__main__':
    print(Solution().ladderLength('qa', 'sq', ["si","go","se","cm","so","ph","mt","db","mb","sb","kr","ln","tm","le","av","sm","ar","ci","ca","br","ti","ba","to","ra","fa","yo","ow","sn","ya","cr","po","fe","ho","ma","re","or","rn","au","ur","rh","sr","tc","lt","lo","as","fr","nb","yb","if","pb","ge","th","pm","rb","sh","co","ga","li","ha","hz","no","bi","di","hi","qa","pi","os","uh","wm","an","me","mo","na","la","st","er","sc","ne","mn","mi","am","ex","pt","io","be","fm","ta","tb","ni","mr","pa","he","lr","sq","ye"]))
    
    """
    a = {
        0: {
            's': ['si', 'se', 'so', 'sb', 'sm', 'sn', 'sr', 'sh', 'st', 'sc', 'sq'], 
            'g': ['go', 'ge', 'ga'], 
            'c': ['cm', 'ci', 'ca', 'cr', 'co'], 
            'p': ['ph', 'po', 'pb', 'pm', 'pi', 'pt', 'pa'], 
            'm': ['mt', 'mb', 'ma', 'me', 'mo', 'mn', 'mi', 'mr'], 
            'd': ['db', 'di'], 
            'k': ['kr'], 'l': ['ln', 'le', 'lt', 'lo', 'li', 'la', 'lr'], 
            't': ['tm', 'ti', 'to', 'tc', 'th', 'ta', 'tb'], 
            'a': ['av', 'ar', 'au', 'as', 'an', 'am'], 
            'b': ['br', 'ba', 'bi', 'be'], 
            'r': ['ra', 're', 'rn', 'rh', 'rb'],
            'f': ['fa', 'fe', 'fr', 'fm'], 
            'y': ['yo', 'ya', 'yb', 'ye'], 
            'o': ['ow', 'or', 'os'], 
            'h': ['ho', 'ha', 'hz', 'hi', 'he'], 
            'u': ['ur', 'uh'], 
            'n': ['nb', 'no', 'na', 'ne', 'ni'], 
            'i': ['if', 'io'], 
            'q': ['qa'], 
            'w': ['wm'], 
            'e': ['er', 'ex']}, 
         1: {
             'i': ['si', 'ci', 'ti', 'li', 'bi', 'di', 'hi', 'pi', 'mi', 'ni'], 
             'o': ['go', 'so', 'to', 'yo', 'po', 'ho', 'lo', 'co', 'no', 'mo', 'io'], 
             'e': ['se', 'le', 'fe', 're', 'ge', 'me', 'ne', 'be', 'he', 'ye'], 
             'm': ['cm', 'tm', 'sm', 'pm', 'wm', 'am', 'fm'], 
             'h': ['ph', 'rh', 'th', 'sh', 'uh'], 
             't': ['mt', 'lt', 'st', 'pt'], 
             'b': ['db', 'mb', 'sb', 'nb', 'yb', 'pb', 'rb', 'tb'], 
             'r': ['kr', 'ar', 'br', 'cr', 'or', 'ur', 'sr', 'fr', 'er', 'mr', 'lr'], 
             'n': ['ln', 'sn', 'rn', 'an', 'mn'], 
             'v': ['av'], 
             'a': ['ca', 'ba', 'ra', 'fa', 'ya', 'ma', 'ga', 'ha', 'qa', 'na', 'la', 'ta', 'pa'], 
             'w': ['ow'], 
             'u': ['au'], 
             'c': ['tc', 'sc'], 
             's': ['as', 'os'], 
             'f': ['if'], 
             'z': ['hz'], 
             'x': ['ex'], 
             'q': ['sq']}}
        """