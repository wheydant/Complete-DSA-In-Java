# [Leetcode - SQL 50](https://leetcode.com/studyplan/top-sql-50/)

## SELECT

### 1. [Recyclable and Low Fat Products](https://leetcode.com/problems/recyclable-and-low-fat-products/description/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	select product_id from Products where low_fats = 'Y' and recyclable = 'Y';
	```

### 2. [Find Customer Referee](https://leetcode.com/problems/find-customer-referee/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT name FROM Customer where NVL(referee_id, 0) <> 2
	```

### 3. [Big Countries](https://leetcode.com/problems/big-countries/description/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT name, population, area FROM World WHERE population >= 25000000 OR area >= 3000000 --Gives better result than WHERE area >= 3000000 OR population >= 25000000
	```

### 4. [Article Views I](https://leetcode.com/problems/article-views-i/description/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT DISTINCT(author_id) AS id FROM Views WHERE author_id = viewer_id ORDER BY id
	```

>**Note -** Oracle uses ORDER BY and not SORT BY

### 5. [Invalid Tweets](https://leetcode.com/problems/invalid-tweets/description/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT tweet_id FROM Tweets where LENGTH(content) > 15
	```

>**Note -** Oracle and MySQL uses LENGTH() to find values length

## Basic Joins

### 6. [Replace Employee ID With The Unique Identifier](https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/description/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
		/* Write your PL/SQL query statement below */
		SELECT uni.unique_id, emp.name
		FROM Employees emp, EmployeeUNI uni
		WHERE emp.id = uni.id(+)
	```

>**Note -** (+) denotes left join i.e. take emp everything and optional join if value exists in uni

### 7. [Product Sales Analysis I](http://leetcode.com/problems/product-sales-analysis-i/description/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
		/* Write your PL/SQL query statement below */
		SELECT prod.product_name, sal.year, sal.price
		FROM Product prod, Sales sal
		WHERE prod.product_id = sal.product_id
	```

### 8. [Customer Who Visited but Did Not Make Any Transactions](https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/?envType=study-plan-v2&envId=top-sql-50)

Solution - 
	```SQL
		/* Write your PL/SQL query statement below */
		SELECT customer_id, COUNT(1) as count_no_trans
		FROM VISITS
		WHERE VISIT_ID NOT IN (
			SELECT DISTINCT(VISIT_ID)
			FROM TRANSACTIONS
		)
		GROUP BY CUSTOMER_ID
	```

LEFT EXCLUSION - 
	```SQL
	/* Write your PL/SQL query statement below */
	SELECT customer_id, COUNT(1) as count_no_trans
	FROM VISITS v
	LEFT OUTER JOIN  TRANSACTIONS t ON v.visit_id = t.visit_id 
	WHERE t.visit_id is null
	GROUP BY CUSTOMER_ID
	```

	```SQL
	SELECT customer_id, COUNT(1) as count_no_trans
	FROM VISITS v, TRANSACTIONS t 
	WHERE v.visit_id = t.visit_id(+)
	AND t.visit_id is null
	GROUP BY CUSTOMER_ID
	```

### 9. [Rising Temperature](https://leetcode.com/problems/rising-temperature/description/?envType=study-plan-v2&envId=top-sql-50)

	```SQL
	/* Write your PL/SQL query statement below */
	Select a.id AS id 
	FROM Weather a, Weather b
	WHERE a.recordDate = (b.recordDate + 1)
	AND a.temperature > b.temperature
	```

>**Note -** `Date + 1` automatically calculate next date

### 10. [Average Time of Process per Machine](https://leetcode.com/problems/average-time-of-process-per-machine/description/?envType=study-plan-v2&envId=top-sql-50)

	```SQL
	/* Write your PL/SQL query statement below */
	Select st.machine_id, ROUND(AVG(et.timestamp - st.timestamp), 3) AS processing_time
	FROM Activity st, Activity et
	WHERE st.machine_id = et.machine_id
	AND st.process_id = et.process_id
	AND st.activity_type = 'start'
	AND et.activity_type = 'end'
	GROUP BY st.machine_id
	```

>**Note -** `ROUND` and `AVG` Avg needs a GROUP BY

### 11. [Employee Bonus](https://leetcode.com/problems/employee-bonus/description/?envType=study-plan-v2&envId=top-sql-50)

	```SQL
	/* Write your PL/SQL query statement below */
	SELECT emp.name, bon.bonus
	FROM Employee emp, Bonus bon
	WHERE emp.empId = bon.empId(+)
	AND (
		bon.bonus < 1000 OR
		bon.bonus IS NULL
	)
	```

>**Note -** `(+)` Means it can be null

### 12. [Students and Examinations](https://leetcode.com/problems/students-and-examinations/description/?envType=study-plan-v2&envId=top-sql-50)

	```SQL
	/* Write your PL/SQL query statement below */

	SELECT st.student_id, st.student_name, sb.subject_name, count(ex.student_id) as attended_exams
	FROM Students st
	CROSS JOIN Subjects sb
	Left JOIN Examinations ex 
		ON ex.subject_name = sb.Subject_name
		AND ex.student_id = st.student_id
	Group BY st.student_id, st.student_name, sb.subject_name
	ORDER BY st.student_id, sb.subject_name
	```

>**Note -** Cross Join to take all the student and subject combination and then attach a left join to check if he has appeared or not. Subject_name addition in Group By is mandatory as it is one of the field which will be displayed

### 13. [Managers with at Least 5 Direct Reports](https://leetcode.com/problems/managers-with-at-least-5-direct-reports/description/?envType=study-plan-v2&envId=top-sql-50)

	```SQL
	/* Write your PL/SQL query statement below */
	SELECT name
	FROM Employee
	WHERE id IN (
		SELECT DISTINCT(managerId)
		FROM Employee
		GROUP BY managerId
		HAVING COUNT(*) >= 5
	)
	```

	```SQL
	/* Write your PL/SQL query statement below */
	SELECT man.name
	FROM Employee man, Employee emp
	WHERE emp.managerId = man.id
	GROUP BY man.id, man.name
	HAVING COUNT(*) >= 5
	```

>**Note -** `HAVING` is the best, Also in `GROUP BY` We can have multiple unused columns but can display only those columns which are group by.

### 14. [Confirmation Rate](https://leetcode.com/problems/confirmation-rate/description/?envType=study-plan-v2&envId=top-sql-50)

	```SQL
	/* Write your PL/SQL query statement below */
	SELECT sig.user_id,
		ROUND(
			NVL(
				SUM(CASE WHEN con.action = 'confirmed' THEN 1 ELSE 0 END)
				/ NULLIF(COUNT(con.user_id), 0),
				0
			)
			, 
			2
		) AS confirmation_rate
	FROM Signups sig, Confirmations con
	WHERE sig.user_id = con.user_id(+)
	GROUP BY sig.user_id
	```

	```SQL
	/* Write your PL/SQL query statement below */
	SELECT sig.user_id,
		ROUND(
			NVL(
				AVG(CASE WHEN con.action = 'confirmed' THEN 1 ELSE 0 END),
				0
			)
			, 
			2
		) AS confirmation_rate
	FROM Signups sig, Confirmations con
	WHERE sig.user_id = con.user_id(+)
	GROUP BY sig.user_id
	```

>**Note -** `AVG` and `SUM` start using it well. NULLIF(a, b) if a==b then null else a