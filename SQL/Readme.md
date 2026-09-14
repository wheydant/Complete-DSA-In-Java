# [Leetcode - SQL 50](https://leetcode.com/studyplan/top-sql-50/)

## SELECT

1. [Recyclable and Low Fat Products](https://leetcode.com/problems/recyclable-and-low-fat-products/description/?envType=study-plan-v2&envId=top-sql-50)

	Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	select product_id from Products where low_fats = 'Y' and recyclable = 'Y';
	```

2. [Find Customer Referee](https://leetcode.com/problems/find-customer-referee/?envType=study-plan-v2&envId=top-sql-50)

	Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT name FROM Customer where NVL(referee_id, 0) <> 2
	```

3. [Big Countries](https://leetcode.com/problems/big-countries/description/?envType=study-plan-v2&envId=top-sql-50)

	Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT name, population, area FROM World WHERE population >= 25000000 OR area >= 3000000 --Gives better result than WHERE area >= 3000000 OR population >= 25000000
	```

4. [Article Views I](https://leetcode.com/problems/article-views-i/description/?envType=study-plan-v2&envId=top-sql-50)

	Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT DISTINCT(author_id) AS id FROM Views WHERE author_id = viewer_id ORDER BY id
	```

	>**Note -** Oracle uses ORDER BY and not SORT BY

5. [Invalid Tweets](https://leetcode.com/problems/invalid-tweets/description/?envType=study-plan-v2&envId=top-sql-50)

	Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT tweet_id FROM Tweets where LENGTH(content) > 15
	```

	>**Note -** Oracle and MySQL uses LENGTH() to find values length