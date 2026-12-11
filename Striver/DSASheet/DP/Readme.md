# Sheet

https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet

## 1D DP

1. [X][Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
2. [X][Frog Jump](https://takeuforward.org/practice/dsa/frog-jump)
3. [X][Frog Jump With K Distance](https://takeuforward.org/practice/dsa/frog-jump-with-k-distances)
4. [X][Maximum Sum of Non Adjacent Elements](https://takeuforward.org/practice/dsa/maximum-sum-of-non-adjacent-elements)
5. [X][House Robber](https://leetcode.com/problems/house-robber/description/)

## 2D DP

6. [X][Ninja's Training](https://takeuforward.org/practice/dsa/ninja's-training)

	>**Note :** Perfect initialization of 2D DP - `dp = [[float('inf') for _ in range(4)] for _ in range(n + 1)]`

## DP on Grids

7. [X][Unique Paths](https://leetcode.com/problems/unique-paths/description/)
8. [X][Unique Paths II](https://leetcode.com/problems/unique-paths-ii/description/)
9. [X][Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/description/)
10. [X][Triangle](https://leetcode.com/problems/triangle/description/)

	>**Note :** [Neetcode](https://www.youtube.com/watch?v=OM1MTokvxs4) `for row in triangle[::-1]:` => Iterate in a reverse order; `for i, n in enumerate(row):`=> Enumerate returns index and the value

11. [X][Cherry Pickup II](https://leetcode.com/problems/cherry-pickup-ii/description/)
	>**Note :** [Neetcode](http://youtube.com/watch?v=c1stwk2TbNk) Lot of great technique for dp in python then checking bound condition etc. Great explanation for Tabulation

12. [X][Count Square Submatrices with All Ones](https://leetcode.com/problems/count-square-submatrices-with-all-ones/description/)

	[Neetcode](https://www.youtube.com/watch?v=5Li-cR5h_uw) ton to learn from this guy

## DP on Stocks

13. [X][Best Time to Buy and Sell Stock](http://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/)

14. [X][Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/description/)

15. [X][Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/description/)

	>**Note :** Using `- prices[i]` for buy is something to note. Great [Video](https://www.youtube.com/watch?v=37s1_xBiqH0). Use `nonlocal <variable_name>` when changing outer function variable

16. [X][Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/description/)

17. [X][Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/description/)

18. [X][Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/description/)

## DP on Subsequence

19. [X][Subset sum equals to target](https://takeuforward.org/practice/dsa/subset-sum-equals-to-target)

20. [X][Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/description/)

>**Note :** Memoization can be optimized you just have to find a way to avoid unnecessary recursive call and filling the the cache.

21. [X][Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/description/)

22. [X][Count Subset with sum K](https://takeuforward.org/practice/dsa/count-subsets-with-sum-k)

23. [X][Count partitions with given difference](https://takeuforward.org/practice/dsa/count-partitions-with-given-difference)

24. [X][0 and 1 Knapsack](https://takeuforward.org/practice/dsa/0-and-1-knapsack)

25. [X][Coin Change](https://leetcode.com/problems/coin-change/)

26. [X][Target Sum](https://leetcode.com/problems/target-sum/description/)

27. [X][Coin Change II](https://leetcode.com/problems/coin-change-ii/description/)

28. [X][Unbounded knapsack](https://takeuforward.org/practice/dsa/unbounded-knapsack)

29. [X][Rod cutting](https://takeuforward.org/practice/dsa/rod-cutting-problem)

## LIS

30. [X][Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/description/)

31. [X][Print Longest Increasing Subsequence](https://takeuforward.org/practice/dsa/print-longest-increasing-subsequence)

32. [X][Largest Divisible Subset](https://leetcode.com/problems/largest-divisible-subset/description/)

Very Nice Explanation and Complexity analysis [Neetcode](https://www.youtube.com/watch?v=O-aXzrDB49w)

>**Note :** List can be appended direct `[1, 2] + [3, 4]`. To traverse from n -> 0 `for i in reversed(range(n)):`

33. [X][Longest String Chain](https://leetcode.com/problems/longest-string-chain/description/)

34. [X][Longest Bitonic Subsequence](https://takeuforward.org/practice/dsa/longest-bitonic-subsequence?tab=submissions)

35. [X][Number of Longest Increasing Subsequence](https://leetcode.com/problems/number-of-longest-increasing-subsequence/submissions/2205613423/)

## DP on String

36. [X][Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)

37. [X][Longest common substring](https://takeuforward.org/practice/dsa/longest-common-substring)

38. [X][Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/description/)

39. [X][Minimum Insertion Steps To Make A String Palindrome](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/description/)

40. [X][Delete Operation for Two Strings](https://leetcode.com/problems/delete-operation-for-two-strings/description/)

41. [X][Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/description/)

42. [X][Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/description/)

43. [X][Edit Distance](https://leetcode.com/problems/edit-distance/description/)

44. [X][Wildcard Matching](https://leetcode.com/problems/wildcard-matching/description/)

45. [X][Word Break](https://leetcode.com/problems/word-break/description/)

>**Note :** Very different solution

46. [ ][Count Palindromic Subsequences](https://leetcode.com/problems/count-palindromic-subsequences/description/)

## MCM

47. [X][Matrix chain multiplication](https://takeuforward.org/practice/dsa/matrix-chain-multiplication)

48. [X][Burst Balloons](https://leetcode.com/problems/burst-balloons/description/)

49. [X][Palindrome Partitioning II](https://leetcode.com/problems/palindrome-partitioning-ii/description/)

>**Notes :** Weird solution Precompute Palindromes

50. [X][Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum/description/)

51. [X][Minimum Cost to Cut a Stick](https://leetcode.com/problems/minimum-cost-to-cut-a-stick/)

52. [X][Parsing A Boolean Expression](https://leetcode.com/problems/parsing-a-boolean-expression/description/)