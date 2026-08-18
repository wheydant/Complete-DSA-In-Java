from collections import deque
import sys
from typing import List


class NotCorrectSolution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        q = deque([(beginWord, 1, [beginWord])])
        n = len(beginWord)

        beginEndList = []
        smallestSteps = sys.maxsize
        while q:
            word, steps, curStrList = q.popleft()
            visited = set(curStrList)
            if steps > smallestSteps:
                break

            if word == endWord:
                smallestSteps = steps
                beginEndList.append(curStrList)
                continue

            word_list = list(word)
            for i in range(n):
                original = word_list[i]

                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == original:
                        continue

                    word_list[i] = c
                    new_word = "".join(word_list)

                    if new_word in wordSet and new_word not in visited:
                        newList = curStrList.copy()
                        newList.append(new_word)
                        q.append((new_word, steps + 1, newList))

                word_list[i] = original

        return beginEndList
    
from collections import defaultdict, deque
from typing import List

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return []

        parents = defaultdict(set)
        level = {beginWord}
        n = len(beginWord)
        found = False

        while level and not found:
            next_level = set()
            """
            wordSet = {"hot", "dot", "lot", "dog", "log", "cog"}
            level = {"hot", "dot"}
            wordSet -= level => wordSet = {"lot", "dog", "log", "cog"}
            """
            wordSet -= level  # prevent revisiting previous level words
            
            # Work as standard BFS
            for word in level:
                word_chars = list(word)

                for i in range(n):
                    original = word_chars[i]

                    for c in "abcdefghijklmnopqrstuvwxyz":
                        if c == original:
                            continue

                        word_chars[i] = c
                        new_word = "".join(word_chars)

                        if new_word in wordSet:
                            next_level.add(new_word)
                            # Build a parent stream to endWord and trace back
                            parents[new_word].add(word)
                            if new_word == endWord:
                                found = True

                    word_chars[i] = original
            
            # Levels get filtered each time and visited is also handled
            level = next_level

        if not found:
            return []

        res = []

        def backtrack(word, path):
            if word == beginWord:
                # using [::-1] makes the copy and append at front
                res.append(path[::-1])
                return
            for p in parents[word]:
                # Good way of adding p
                backtrack(p, path + [p])

        backtrack(endWord, [endWord])
        return res
        
if __name__ == '__main__':
    print(Solution().findLadders("hit", "cog", ["hot","dot","dog","lot","log","cog"]))