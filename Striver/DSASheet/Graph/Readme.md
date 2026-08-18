# Graph

[Sheet](https://takeuforward.org/dsa/strivers-a2z-sheet-learn-dsa-a-to-z)

## Learning

1. [X][Connected Component](https://takeuforward.org/data-structure/connected-components)
2. [X][DFS](https://takeuforward.org/data-structure/depth-first-search-dfs)

## BFS/DFS
1. [X][Number of Provinces](https://leetcode.com/problems/number-of-provinces/description/)
2. [X][Rotting Oranges](https://leetcode.com/problems/rotting-oranges/description/)
3. [X][Flood Fill Algorithm](https://leetcode.com/problems/flood-fill/)
4. [X][Cycle Detection in Undirected Graph(BFS)](https://leetcode.com/problems/course-schedule/)
5. [X][Cycle Detection in Undirected Graph](https://leetcode.com/problems/course-schedule/)
	>**Note :** Not a normal BFS, needs indegree array to track the order of occurrence, try thinking out of the box even when familiar question appears
6. [X][Distance of nearest Cell having one](https://leetcode.com/problems/01-matrix/)
	>**Note :** Again something similar was used broaden your imagination. BFS from solution to question
7. [X][Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)
8. [X][Number of enclaves](https://leetcode.com/problems/number-of-enclaves/)
	>**Note :** Slight changes fixes the TLE issue. Same as above.
9. [X][Word Ladder I](https://leetcode.com/problems/word-ladder/)
	>**Note :** I think of simple solutions, Think out of the box rather than checking existing all the words they created new word in each position and checked if it can fit
	>**Note :** Set in python uses hashing thus asking in a set returns efficiently
10. [X][Word Ladder II](https://leetcode.com/problems/word-ladder-ii/)
	
	Very outoff the box must visit again question

11. [X][Number of Islands](https://leetcode.com/problems/number-of-islands/)

	BFS for every island

12. [X][Bipartite Graph(DFS)](https://leetcode.com/problems/is-graph-bipartite/)

	>**Note :** Biparte means neighbors can not be same color, also using `-1 and 1` is great we can simply multiply with -1 to get alternating color. [Neet Code](https://www.youtube.com/watch?v=mev55LTubBY)

13. [X][Cycle Detection in Directed Graph(DFS)](https://leetcode.com/problems/course-schedule-ii/discuss/293048/detecting-cycle-in-directed-graph-problem)

## Topo Sort

1. [X][Topo Sort](https://takeuforward.org/data-structure/topological-sort-algorithm-dfs-g-21)

	It uses Stack as helping node
	
2. [X][Topological Sort or Kahn's Algorithm](https://takeuforward.org/data-structure/topological-sort-algorithm-dfs-g-21)

	BFS with indegree is Kahn's algorithm

3. [X][Detect a cycle in Directed Graph](https://leetcode.com/problems/course-schedule/)
4. [X][Course Schedule I](https://leetcode.com/problems/course-schedule/)
5. [X][Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)
6. [X][Find eventual safe state](https://leetcode.com/problems/find-eventual-safe-states/)

	[Neet Code](https://www.youtube.com/watch?v=Re_v0j0CRsg) I should think little bit more on this problem I didn't come up with the thought single pass can either validate or not validate if its safe or not. So no repetitive iterations will be needed

	Do revisit

7. [X][Alien Dictionary](https://leetcode.com/problems/alien-dictionary/solution/) `Leetcode Premium`

	There is a new alien language that uses the English alphabet. However, the oreder among the letters is unknown.
	You are given a list of string words from the alien language's dictionary, where the strings in words are sorted lexicographically by the rules of this new language.
	Return a string of the unique letters in the new alien language sorted in lexicographically increasing order by the new language's rules. If there is no solution return "". If there are multiple solutions return any of them.
	A string s is lexicographically smaller than a string t if at the first letter where they differ, the letter in s comes before the letter in t in the alien language. If the first min(s.length, t.length) letters are the same, the s is smaller if and only if s.length < t.length.

	[Neet Code](https://www.youtube.com/watch?v=6kTZYvNNyps)

## Shortest Path

1. [X][Shortest path in undirected graph with unit weights](https://takeuforward.org/data-structure/shortest-path-in-undirected-graph-with-unit-distance-g-28)

	DFS is not efficient, making unnecessary calls. BFS is better we go level by level

2. [X][Shortest path in DAG](https://takeuforward.org/data-structure/shortest-path-in-directed-acyclic-graph-topological-sort-g-27)
	Brute Force, Topo sort

3. [X][Dijkstra's Algorithm](https://takeuforward.org/data-structure/dijkstras-algorithm-using-set-g-33)

	Almost Same like Topo Sort
	>**Note :** Dijkstra’s Algorithm does not work with negative weights or negative cycles

4. [X][Why priority Queue is used in Dijkstra's Algorithm](https://takeuforward.org/data-structure/dijkstras-algorithm-using-priority-queue-g-32)
5. [X][Shortest Distance in a Binary Maze](https://leetcode.com/problems/shortest-path-in-binary-matrix/)
6. [X][Path with minimum effort](https://leetcode.com/problems/path-with-minimum-effort/)

	Dijkstra's Algo implementation [NeetCode](https://www.youtube.com/watch?v=XQlxCCx2vI4) 
	>**Note :** Rather than using a complete matrix use set for vis `vis = set()` compare - `if (r, c) in vis:` add - `vis.add((r, c))`. Compare edge case `if (r, c) == (ROWS - 1, COLS - 1):`

7. [X][Cheapest flight within K stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/)

	**Bellman Ford Algorithm** [Neetcode](https://www.youtube.com/watch?v=5eIK3zUdYmE) - Check every edges reachability level wise. Poor performance on Neetcode's code minor optimization is tracking if no update then break

8. [X][Network Delay Time](https://leetcode.com/problems/network-delay-time/)

	Better understanding of Dijkstra

9. [X][Number of ways to arrive at destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/)

	Very different and difficult problem. [Neet code](https://www.youtube.com/watch?v=VFCzKOH1hnk)

10. [X][Minimum multiplications to reach end](https://takeuforward.org/graph/g-39-minimum-multiplications-to-reach-end)

	Very different Take on Dijkstra. Bellman and Dijkstra combination works very well.

11. [X][Bellman Ford Algorithm](https://takeuforward.org/data-structure/bellman-ford-algorithm-g-41)

	- If there is undirected graph change it to directed graph it works fine.
	- Edges can be in any order
	- Relax N - 1 times, in worst case if the last node is relaxed at the first and so on we will eventually relax all the nodes
	- If there is a negative cycle the value will still reduce on Nth cycle.
	
12. [X][Floyd Warshall Algorithm](https://takeuforward.org/data-structure/floyd-warshall-algorithm-g-42)

	- Brute force method where each path is explored 
	- Multi node computation
	- Helps in detecting negative cycles
	- Adjacent Matrix is used can be used for both directed and undirected
	- Compute all the paths in the matrix
	- For negative cycle computation if n -> n cost is less than 0

13. [X][Find the city with smallest number of neighbors](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) - Floyd Warshall Implementation

## Minimum Spanning Tree/Disjoint Set
1. [X][MST Theory](https://takeuforward.org/data-structure/minimum-spanning-tree-theory-g-44)
	Tree which connects all the nodes with minimum weight sum
2. [X][Prim's Algorithm](https://takeuforward.org/data-structure/prims-algorithm-minimum-spanning-tree-c-and-java-g-45)

	Start from any node when weighted undirected graph, simple Heappush Heappop algorithm. Fetch lowest link to the nearest node.

3. [X][Disjoin Set](https://takeuforward.org/data-structure/disjoint-set-union-by-rank-union-by-size-path-compression-g-46)

	Python Code  - [DisjoinSet](./DisjoinSet.py)
	
4. [X][Find the MST weight](https://takeuforward.org/data-structure/prims-algorithm-minimum-spanning-tree-c-and-java-g-45)
5. [X][Number of operations to make network connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/)
	Disjoin Set problem. Need to relax the edges once at the end of all the traversal
	>**Note :** par = list(range(n)) Array of 1,2,3..n. ult_parents = list(set(par)) set of unique number. another method clusters = len({par[i] for i in range(n)})
6. [X][Most stones removed with same row or column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/)
	Helped by an hint. Very hard and tricky ps
7. [X][Accounts merge](https://leetcode.com/problems/accounts-merge/)
	Logic was easy of Disjoin Set but formulating final ans was struggle.
	>**Note :** Fetch loop from 1:n `for email in accounts[i][1:]`. Dictionary with set `groups = defaultdict(set)`
8. [X][Number of Islands II](https://leetcode.com/problems/number-of-islands-ii/) [TUF](https://takeuforward.org/graph/number-of-islands-ii-online-queries-dsu-g-51)
	>**Note :**`represent 2D into 1D row*m + col`
9. [X][Making a large island](https://leetcode.com/problems/making-a-large-island/) 
	Hard but Fun Question once learning Union By Size. While calculating union in matrix consider only visited nodes
10. [X][Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/)
	Not at all intuitive to solve using union find

## Other Algorithms

1. [X][Bridges in Graph](https://leetcode.com/problems/critical-connections-in-a-network/discuss/382385/find-bridges-in-a-graph) - Tarjan's Algorithm
	[Apna College](https://www.youtube.com/watch?v=6h1SucBNxgc)
2. [X][Articulation point in graph](https://takeuforward.org/data-structure/articulation-point-in-graph-g-56) - Implementation of modified Tarjan's algorithm
	[TUF](https://www.youtube.com/watch?v=j1QDfU21iZk)
3. [X][Kosaraju's Algorithm](https://leetcode.com/problems/maximum-number-of-non-overlapping-substrings/discuss/766485/kosaraju-algorithm-on)

	Very Difficult Sum Solution in Chat GPT and [code](./MaximumNumberOfNonOverlappingSubstrings.py)
