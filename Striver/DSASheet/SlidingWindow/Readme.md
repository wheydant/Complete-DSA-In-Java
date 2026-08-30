[Sheet](https://takeuforward.org/dsa/strivers-a2z-sheet-learn-dsa-a-to-z)

# Approach - 

1. Add the element to the right and its effect
2. Check if effect has violated the constrain if so then shrink window from left
3. Calculate the window

# Special Problem(Q5 and Q6) Finding k items

1. Finding exact number is difficult with Sliding window but finding <= k items is easy
2. We find solution using `helper(k) - helper(k - 1)`
3. Important exit condition is `def helper(x): if x < 0: return 0` at times k parameter can be 0 thus finding helper(-1) breaks the code

# Medium Problem

1. [X] [longest-substring-without-repeating-characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/description/)
2. [X] [max-consecutive-ones-iii](https://leetcode.com/problems/max-consecutive-ones-iii/description/)
	Almost there
3. [X] [fruit-into-baskets](https://leetcode.com/problems/fruit-into-baskets/description/)
4. [X] [longest-repeating-character-replacement](https://leetcode.com/problems/longest-repeating-character-replacement/description/)
	Great Question [Neetcode](https://www.youtube.com/watch?v=gqXU1UyA8pk)
	>**Note :** Easy way to get and put in map `count[s[r]] = 1 + count.get(s[r], 0)`. Scan and finds max value in a map `max(count.values())`
5. [X] [binary-subarrays-with-sum](https://leetcode.com/problems/binary-subarrays-with-sum/description/)

	Very out of the box. Normal sliding window cannot solve this problem. [Neetcode](https://www.youtube.com/watch?v=j4JDr4-jvo4) and [Striver](https://youtu.be/XnMdNUkX6VM?si=es1gqBUCJ5jCHhoQ)

6. [X] [count-number-of-nice-subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/description/)
7. [X] [number-of-substrings-containing-all-three-characters](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/description/)
	Very Different Approach [Neetcode](https://www.youtube.com/watch?v=iSf7d2ldp70)
8. [X] [maximum-points-you-can-obtain-from-cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/description/)
	Most asked Question and very different [Neetcode](https://www.youtube.com/watch?v=TsA4vbtfCvo)

# Hard Problem

9. [X] [longest-substring-with-at-most-k-distinct-characters](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/description/) [TUF](https://takeuforward.org/data-structure/longest-substring-with-at-most-k-distinct-characters)
10. [X] [subarrays-with-k-different-integers](https://leetcode.com/problems/subarrays-with-k-different-integers/description/)
11. [X] [minimum-window-substring](https://leetcode.com/problems/minimum-window-substring/description/)
12. [O] [minimum-window-subsequence](https://leetcode.com/problems/minimum-window-subsequence/description/) [TUF](https://takeuforward.org/plus/dsa/problems/minimum-window-subsequence?source=strivers-a2z-dsa-track)
	Weird Solution - [Video](https://www.youtube.com/watch?v=W2DvQcDPD9A)