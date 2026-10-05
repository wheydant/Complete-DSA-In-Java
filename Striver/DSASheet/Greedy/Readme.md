# [TUF Sheet](https://takeuforward.org/dsa/strivers-a2z-sheet-learn-dsa-a-to-z)

## Problems

### Easy

1. [X] [Assign Cookies](https://leetcode.com/problems/assign-cookies/)
2. [X] [Fractional Knapsack](https://takeuforward.org/data-structure/fractional-knapsack-problem-greedy-approach/)

	>**Note :** `list.sort(key=lambda x: x.ratio, reverse=True)` Sort as per a condition lambda x: denotes content of list, reverse=True makes it descending

3. [X] [Lemonade Change](https://leetcode.com/problems/lemonade-change/)
4. [X] [Valid Paranthesis Checker](https://leetcode.com/problems/valid-parenthesis-string/)

	Intuition wise solution would have been DP calculating all the probabilities. Tricky approach - (Neetcode)[https://www.youtube.com/watch?v=QhPdNS143Qg]

### Medium Hard

5. [X] [N meetings in one room](https://takeuforward.org/data-structure/n-meetings-in-one-room)

	>**Note :** If first condition in sorting is same `meetings.sort(key=lambda x: (x.end, x.start))`
6. [X] [Jump Game - I](https://leetcode.com/problems/jump-game/)
7. [X] [Jump Game II](https://leetcode.com/problems/jump-game-ii/)
8. [X] [Minimum number of platforms required for a railway](https://takeuforward.org/data-structure/minimum-number-of-platforms-required-for-a-railway)
	Not Always sorting think out of the box
9. [X] [Job sequencing Problem](https://takeuforward.org/data-structure/job-sequencing-problem)
	
	>**Note :** Sorting ArrayList in Java `jobs.sort(Comparator.comparingInt((Job j) -> j.deadline).thenComparing((Job j) -> j.profit, Comparator.reverseOrder()));
	`
10. [X] [Candy](https://leetcode.com/problems/candy/)

	Always out of the box [NeetCode](https://www.youtube.com/watch?v=1IzCRCcK17A)

11. [X] [Shortest Job First](https://takeuforward.org/Greedy/shortest-job-first-or-sjf-cpu-scheduling)
12. [] [Program for Least Recently Used (LRU) Page Replacement Algorithm](https://takeuforward.org/data-structure/program-for-least-recently-used-lru-page-replacement-algorithm)
13. [X] [Insert Interval](https://leetcode.com/problems/insert-interval/)
14. [X] [Merge Intervals](https://leetcode.com/problems/merge-intervals/)
15. [X] [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)

	>**Note:** Traverse `for start, end in intervals[1:]:` Elements in an 2d array from 1st index