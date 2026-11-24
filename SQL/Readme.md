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
SELECT name, population, area FROM World WHERE population >= 25000000 OR area >= 3000000 --Gives better result than WHERE area >=3000000 OR population >= 25000000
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

![Joins](02_sql_joins_quick_reference.png)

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

## Basic Aggregrate Functions

Functions are - 

1. COUNT()
2. SUM()
3. AVG()
4. MIN()
5. MAX()

### 15. [Not Boring Movies](https://leetcode.com/problems/not-boring-movies/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
SELECT * FROM Cinema
WHERE MOD(ID, 2) <> 0
AND DESCRIPTION <> 'boring'
ORDER BY RATING DESC
```

>**Note -** `MOD` ID%2. We haven't utilize Aggregate function

### 16. [Average Selling Price](https://leetcode.com/problems/average-selling-price/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
Select p.product_id,
	ROUND(
		NVL( SUM(p.price * u.units) / NULLIF(SUM(u.units), 0 ) , 0)
		, 2
	) AS average_price
FROM Prices p
LEFT JOIN UnitsSold u ON p.product_id = u.product_id 
	AND u.purchase_date BETWEEN p.start_date AND p.end_date
-- WHERE p.start_date <= u.purchase_date
-- AND u.purchase_date <= p.end_date
GROUP BY P.PRODUCT_ID
```

>**Note -** Writing the condition in left join makes it optional but specifying it inside where makes it explicit

### 17. [Project Employees I](http://leetcode.com/problems/project-employees-i/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
SELECT p.project_id,
	ROUND(AVG(e.experience_years), 2) as average_years
FROM Project p
LEFT JOIN Employee e 
	ON p.employee_id = e.employee_id
GROUP BY p.project_id
```

### 18. [Percentage of Users Attended a Contest](https://leetcode.com/problems/percentage-of-users-attended-a-contest/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
SELECT R.CONTEST_ID,
	ROUND(
		(COUNT(*) * 100)/
		(SELECT COUNT(*) FROM Users)
	, 2) AS percentage
FROM Register R
LEFT JOIN Users U
ON R.user_id = U.user_id
GROUP BY R.contest_id
ORDER BY percentage Desc, R.Contest_ID ASC
```

### 19. [Queries Quality and Percentage](https://leetcode.com/problems/queries-quality-and-percentage/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
SELECT query_name,
	ROUND(
		AVG(rating/position)
	, 2) as quality,
	ROUND(
		(SUM(
			CASE
				WHEN rating < 3 THEN 1
				ELSE 0 
			END
		) * 100 )/
		COUNT(*)
	, 2) as poor_query_percentage
FROM Queries
Group By query_name
```

### 20. [Monthly Transactions I](https://leetcode.com/problems/monthly-transactions-i/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
SELECT TO_CHAR(trans_date, 'YYYY-MM') AS month,
	country,
	COUNT(*) AS trans_count,
	SUM(
		CASE
			WHEN state = 'approved' THEN 1
			ELSE 0
		END
	) AS approved_count,
	SUM(amount) AS trans_total_amount,
	SUM(
		CASE
			WHEN state = 'approved' THEN amount
			ELSE 0
		END
	) AS approved_total_amount
FROM Transactions
GROUP BY country, TO_CHAR(trans_date, 'YYYY-MM')
```

### 21. [Immediate Food Delivery II](https://leetcode.com/problems/immediate-food-delivery-ii/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
SELECT ROUND(
	SUM(
		CASE 
			WHEN ORDER_DATE = customer_pref_delivery_date THEN 1
			ELSE 0
		END
	) * 100 /COUNT(*)
	, 2) AS immediate_percentage
FROM (
	SELECT ORDER_DATE, customer_pref_delivery_date, ROW_NUMBER() OVER (
		PARTITION BY customer_id
		ORDER BY order_date
	) AS rn  FROM Delivery
)
WHERE rn = 1
```

>**Note :** Great Question for sure use of Analytical Query ROW_NUMBER and everything beauty

### 22. [Game Play Analysis IV](https://leetcode.com/problems/game-play-analysis-iv/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT (
	ROUND(
		NVL(
			COUNT(DISTINCT(a.player_id)) / MAX(total.total_players)
		, 0)
	, 2)
) AS fraction
FROM Activity a, Activity b, (
	SELECT COUNT(DISTINCT player_id) AS total_players
	FROM Activity
) total
WHERE a.player_id = b.player_id
AND a.event_date = b.event_date + 1
AND b.event_date = (
	SELECT MIN(c.event_Date)
	FROM ACtivity c
	WHERE c.player_id = b.player_id
)
-- GROUP BY total.total_players
```

> **Note -** Use a **self-join** to find consecutive login dates, but ensure one date is the player's **first login** using `MIN(event_date)`. Use `COUNT(DISTINCT player_id)` to avoid counting the same player multiple times. **Avoid `GROUP BY`** when calculating a single overall fraction, as it returns no rows if no records match. Instead, use aggregate functions like `MAX()` without `GROUP BY` to ensure one result row even when there are no matches. `NVL()` converts the resulting `NULL` fraction to `0`.

## Sorting and Grouping

### 23. [Number of Unique Subjects Taught by Each Teacher](https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT teacher_id, count(distinct(subject_id)) as cnt
FROM Teacher
GROUP BY teacher_id
```

>**Note :** using `count(distinct())` Counts distinct column values

### 24. [1141. User Activity for the Past 30 Days I](https://leetcode.com/problems/user-activity-for-the-past-30-days-i/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
Select TO_CHAR(activity_date, 'YYYY-MM-DD') as day, count(distinct(user_id)) as active_users
FROM Activity
WHERE TRUNC(activity_date) BETWEEN (TO_DATE('2019-07-27', 'YYYY-MM-DD') - 29) AND TO_DATE('2019-07-27', 'YYYY-MM-DD')
GROUP BY TO_CHAR(activity_date, 'YYYY-MM-DD')
```

> **Note -** Use `COUNT(DISTINCT user_id)` to count each active user only once per day. For a 30-day period ending on a given date, use `BETWEEN end_date - 29 AND end_date` because `BETWEEN` is inclusive of both boundaries. Use `TRUNC()` to remove the time component from Oracle dates and `TO_CHAR()` to format the output.

### 25. [1070. Product Sales Analysis III](https://leetcode.com/problems/product-sales-analysis-iii/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT s.product_id, s.year as first_year, s.quantity, s.price
FROM SALES s, (
	SELECT product_id, MIN(YEAR) as first_year
	FROM SALES
	GROUP BY product_id
) fs
WHERE s.product_id = fs.product_id
AND s.year = fs.first_year
SELECT product_id, year as first_year, quantity, price
FROM (
	SELECT product_id, year, quantity, price, MIN(year) OVER (
		PARTITION BY product_id
	) as min_year
	FROM Sales
)
Where year = min_year
```

### 26. [Classes With at Least 5 Students](https://leetcode.com/problems/classes-with-at-least-5-students/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
Select class
FROM Courses
GROUP BY class
HAVING COUNT(*) >= 5
```

### 27. [Find Followers Count](https://leetcode.com/problems/find-followers-count/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT user_id, count(*) as followers_count
FROM Followers
GROUP BY user_id
ORDER BY user_id
```

### 28. [Biggest Single Number](https://leetcode.com/problems/biggest-single-number/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT MAX(num) AS num
FROM (
	SELECT NUM 
	FROM MyNumbers
	GROUP BY num
	HAVING COUNT(*) = 1
)
```

> **Note -** `GROUP BY` creates separate groups, so `MAX(num)` with `GROUP BY num` calculates the maximum within each group rather than across all groups. To find the maximum among values satisfying `HAVING COUNT(*) = 1`, first filter the groups in a subquery, then apply `MAX()` in the outer query. Without `GROUP BY`, aggregate functions return one result row even when the input is empty (`MAX()` returns `NULL`). Search LC 619 — Biggest Single Number in Chatgpt SQL chat.

### 29. [Customers Who Bought All Products](https://leetcode.com/problems/customers-who-bought-all-products/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT customer_id
FROM Customer
GROUP BY customer_id
HAVING COUNT(DISTINCT(product_key)) >= (
	SELECT COUNT(*)
	FROM Product
)
```

## Advanced Select and Joins

### 30. [The Number of Employees Which Report to Each Employee](https://leetcode.com/problems/the-number-of-employees-which-report-to-each-employee/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
# Write your MySQL query statement below
SELECT E.employee_id, E.name, M.reports_count, M.average_age
FROM Employees E, (
	select reports_to, count(*) as reports_count, ROUND(avg(age)) as average_age 
	from employees
	GROUP BY reports_to HAVING count(*) >= 1
	) M
WHERE E.employee_id = M.reports_to
order by E.employee_id
```

```sql
--Better solution
SELECT
	m.employee_id,
	m.name,
	COUNT(e.employee_id) AS reports_count,
	ROUND(AVG(e.age)) AS average_age
FROM Employees m, Employees e
WHERE m.employee_id = e.reports_to
GROUP BY m.employee_id, m.name
ORDER BY m.employee_id;
```

### 31. [Primary Department for Each Employee](https://leetcode.com/problems/primary-department-for-each-employee/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
# Write your MySQL query statement below
SELECT emp.employee_id,
	CASE
		WHEN COUNT(*) = 1 then Department_id
		ELSE (SELECT e.DEPARTMENT_ID FROM Employee e WHERE e.employee_id = emp.employee_id AND e.primary_flag = 'Y')
	END as department_id
FROM employee emp
GROUP BY emp.employee_id
```

### 32. [Triangle Judgement](https://leetcode.com/problems/triangle-judgement/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT X, Y, Z, 
(
	CASE
		WHEN 
			X + Y > Z AND
			Y + Z > X AND
			Z + X > Y 
		THEN 'Yes'
		ELSE 'No'
	END
)
AS triangle
FROM triangle;
```

### 33. [Consecutive Numbers](https://leetcode.com/problems/consecutive-numbers/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
select distinct num as ConsecutiveNums 
from (
	select num,
		lag(num, 1) over (order by id) as prev1,
		lag(num, 2) over (order by id) as prev2
	from Logs order by id
) t
where prev1 = num
AND prev2 = num
```

> **Note -** Use `LAG(num, 1)` and `LAG(num, 2)` with `OVER (ORDER BY id)` to compare the current row against the previous two rows. Filter where all three values are equal to identify numbers appearing at least three times consecutively. Use `DISTINCT` to avoid duplicate results. Oracle does not allow nesting analytic functions such as `LAG()` inside another analytic function.

### 34. [Product Price at a Given Date](https://leetcode.com/problems/product-price-at-a-given-date/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT a.product_id, NVL(b.new_price, 10) as price
FROM (
	SELECT DISTINCT product_id
	FROM Products
) a LEFT JOIN (
	SELECT product_id, new_price,
		Row_number() OVER (PARTITION BY product_id 
		ORDER BY change_date desc) as rn
	FROM Products
	WHERE change_date <= DATE '2019-08-16'
	-- ORDER BY change_date desc
) b ON a.product_id = b.product_id
--WHERE b.rn = 1
AND b.rn = 1
```

> **Note -** Very clever use of row_number and sort by desc. Great example using where in query vs and in join

### 35. [Last Person to Fit in the Bus](https://leetcode.com/problems/last-person-to-fit-in-the-bus/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
Select person_name
FROM (
	SELECT person_name,
	-- Row_Number() over (order by turn desc) as rn,
	turn,
	SUM(weight) OVER (order by turn ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) as loading_weight
	FROM queue
	-- where loading_weight <= 1000
) a
where a.loading_weight <= 1000
order by a.turn desc
FETCH FIRST 1 ROW ONLY
```

	Correct query but leetcode SQL is not supporting modern oracle query

```sql
/* Write your PL/SQL query statement below */
Select person_name 
FROM (
	Select person_name
	FROM (
		SELECT person_name,
		-- Row_Number() over (order by turn desc) as rn,
		turn,
		SUM(weight) OVER (order by turn ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) as loading_weight
		FROM queue
		-- where loading_weight <= 1000
	) a
	where a.loading_weight <= 1000
	order by a.turn desc
)
where rownum = 1
-- FETCH FIRST 1 ROW ONLY
```

### 36. [Count Salary Categories](https://leetcode.com/problems/count-salary-categories/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
SELECT c.category,
	COUNT(a.account_id) AS accounts_count
FROM (
	SELECT 'Low Salary' AS category FROM dual
	UNION ALL
	SELECT 'High Salary' FROM dual
	UNION ALL
	SELECT 'Average Salary' FROM dual
) c
LEFT JOIN (
	SELECT account_id,
		CASE
			WHEN income < 20000 THEN 'Low Salary'
			WHEN income > 50000 THEN 'High Salary'
			ELSE 'Average Salary'
		END AS category
	FROM Accounts
) a
	ON c.category = a.category
GROUP BY c.category
```

```sql
SELECT 'Low Salary' AS category,
	COUNT(CASE WHEN income < 20000 THEN 1 END) AS accounts_count
FROM Accounts
UNION ALL
SELECT 'Average Salary',
	COUNT(CASE WHEN income BETWEEN 20000 AND 50000 THEN 1 END)
FROM Accounts
UNION ALL
SELECT 'High Salary',
	COUNT(CASE WHEN income > 50000 THEN 1 END)
FROM Accounts;
```
> **Note -** Use of dual also using count(category) fetch 1 even when that row doesn't exist somehow

## Subqueries

### 37. [Employees Whose Manager Left the Company](https://leetcode.com/problems/employees-whose-manager-left-the-company/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
	/* Write your PL/SQL query statement below */
	SELECT employee_id
	FROM Employees
	WHERE manager_id NOT IN (
		SELECT DISTINCT employee_id
		from EMPLOYEES
	)
	AND SALARY < 30000
	ORDER BY employee_id
```

### 38. [Exchange Seats](https://leetcode.com/problems/exchange-seats/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
/*
Select 
	CASE
		WHEN MOD(COUNT(*), 2) = 1 AND ROWNUM = COUNT(*) THEN
			id
		WHEN MOD(ROWNUM,2) = 1 THEN
			(id + 1)
		ELSE (id - 1)
	END
AS id, student
FROM
(
	Select * From SEAT
)
*/
SELECT 
	CASE
		WHEN MOD((SELECT count(*) FROM Seat), 2) = 1 
			AND id = (SELECT MAX(id) FROM Seat) THEN id
		WHEN MOD(id, 2) = 1 THEN id + 1
		ELSE id - 1
	END AS id, student
FROM Seat
ORDER BY id
```

> **Note -** `COUNT(*)` is an aggregate function that collapses rows into groups, so it cannot be mixed with individual row columns without appropriate grouping. Use `COUNT(*) OVER()` to calculate the total number of rows while preserving each row. For swapping adjacent seats, use `MOD(id, 2)` to identify odd/even IDs, and preserve the last seat when the total count is odd. Prefer `id` over Oracle's `ROWNUM` when the logic depends on actual seat numbers.

### 39. [Movie Rating](https://leetcode.com/problems/movie-rating/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
/* group function is nested too deeply
SELECT user_id
FROM MovieRating
GROUP BY user_id
HAVING MAX(COUNT(*))
*/
SELECT name AS results FROM
(
	SELECT name
	FROM MovieRating m JOIN Users u ON m.user_id = u.user_id 
	GROUP BY name
	ORDER BY COUNT(*) DESC, name ASC
) WHERE ROWNUM = 1
UNION ALL
SELECT title as results FROM
(
	SELECT title
	FROM MovieRating r JOIN Movies m ON r.movie_id = m.movie_id
	WHERE created_at BETWEEN DATE '2020-02-01' AND '2020-02-29'
	GROUP BY title
	ORDER BY AVG(rating) DESC, title ASC
) WHERE ROWNUM = 1
```

> **Note -** Use `GROUP BY` with `ORDER BY COUNT(*) DESC` to find the user who rated the most movies, and `ORDER BY AVG(rating) DESC` to find the highest-rated movie in February 2020. Add `name ASC` or `title ASC` to handle alphabetical tie-breaking. In Oracle, use an **ordered subquery followed by `WHERE ROWNUM = 1`** to fetch the top result, since `ROWNUM` is assigned before sorting at the same query level. Use `UNION ALL` to combine both results into separate rows. Avoid `MAX(COUNT(*))` in `HAVING`; use `ORDER BY COUNT(*) DESC` instead.

### 40. [Restaurant Growth](https://leetcode.com/problems/restaurant-growth/description/?envType=study-plan-v2&envId=top-sql-50) - Most Difficult so far

```sql
/* Write your PL/SQL query statement below */
/*
Select DISTINCT visited_on, amount, average_amount FROM
(
	SELECT 
		TO_CHAR(visited_on, 'YYYY-MM-DD') AS visited_on,
		sum(amount) over (
			order by visited_on
			range between interval '6' day preceding and current row
		) as amount,
		ROUND(SUM(amount) OVER (
			ORDER BY visited_on
			range between interval '6' day preceding and current row
		)/7, 2) as average_amount,
		-- ROWNUM as rn
		ROW_NUMBER() OVER(ORDER BY visited_on) as rn
	From Customer
	-- OFFSET 6 ROWS
)
WHERE rn > 6
order by visited_on
*/
SELECT 
	TO_CHAR(visited_on, 'YYYY-MM-DD') AS visited_on,
	amount_sum as amount,
	ROUND((amount_sum/7), 2) as average_amount
FROM (
	SELECT visited_on,
		SUM(amount) OVER (
			ORDER BY visited_on
			RANGE BETWEEN INTERVAL '6' DAY PRECEDING AND CURRENT ROW
		) as amount_sum,
		ROW_NUMBER() OVER(ORDER BY visited_on) as rn
		FROM(
			SELECT visited_on, sum(amount) as amount
			FROM Customer
			GROUP BY visited_on
		)
)
WHERE rn > 6
```

> **Note -** For LC 1321 (Restaurant Growth):
> - **Missing `GROUP BY`:** Multiple customers can visit on the same date. First aggregate `SUM(amount)` by `visited_on` to get one row per day.
> - **`ROW_NUMBER()` counts rows, not distinct dates:** Applying it directly to `Customer` means `rn > 6` skips 6 customer records instead of 6 days. Apply it after daily aggregation.
> - **`ROWNUM` vs `ROW_NUMBER()`:** Oracle's `ROWNUM` is assigned before sorting, whereas `ROW_NUMBER() OVER (ORDER BY visited_on)` provides chronological numbering.
> - **`DISTINCT` doesn't fix incorrect aggregation:** It removes duplicate output rows but cannot correct the row numbering. It becomes unnecessary after grouping by date.
> - **Repeated window calculation:** Calculate the 7-day rolling `SUM()` once in a subquery, then use `ROUND(amount / 7, 2)` in the outer query.

> **Note -** For rolling calculations involving dates, first `GROUP BY` the date to combine multiple records from the same day. Use `SUM() OVER (ORDER BY date RANGE BETWEEN INTERVAL '6' DAY PRECEDING AND CURRENT ROW)` for a 7-day rolling sum. Use `ROW_NUMBER() OVER (ORDER BY date)` to skip the first 6 distinct dates, not `ROWNUM`, which counts individual rows and is assigned before sorting. Calculate the rolling sum once and divide by `7` in the outer query.

### 41. [Friend Requests II: Who Has the Most Friends](https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT id, num FROM (
    SELECT id, COUNT(*) as num
    FROM (
        SELECT requester_id as id FROM RequestAccepted
        UNION ALL
        SELECT accepter_id as id FROM RequestAccepted
    )
    GROUP BY id
    ORDER BY num DESC
) WHERE ROWNUM = 1
```

### 42. [Investments in 2016](https://leetcode.com/problems/investments-in-2016/description/?envType=study-plan-v2&envId=top-sql-50)

```SQL
/* Write your PL/SQL query statement below */
Select round(SUM(a.tiv_2016), 2) as tiv_2016
FROM Insurance a
WHERE a.tiv_2015 IN (
    Select distinct b.tiv_2015
    FROM Insurance b
    WHERE a.pid <> b.pid
)
AND NOT EXISTS (
    SELECT 1 FROM Insurance b
    WHERE a.pid <> b.pid
    AND a.lat = b.lat
    AND a.lon = b.lon
)
/* Write your PL/SQL query statement below */
Select SUM(a.tiv_2016) as tiv_2016
FROM Insurance a
WHERE a.tiv_2015 IN (
    Select distinct b.tiv_2015
    FROM Insurance b
    WHERE a.pid <> b.pid
)
AND NOT EXIST (
    SELECT 1 FROM Insurance b
    WHERE a.pid <> b.pid
    AND a.lat = b.lat
    AND a.lon = b.lon
)
/* Checks seperately
AND a.lat NOT IN (
    Select distinct b.lat
    FROM Insurance b
    WHERE a.pid <> b.pid
)
AND a.lon NOT IN (
    Select distinct b.lon
    FROM Insurance b
    WHERE a.pid <> b.pid
)
*/
```

```SQL
SELECT ROUND(SUM(tiv_2016), 2) AS tiv_2016
FROM Insurance
WHERE tiv_2015 IN (
    SELECT tiv_2015
    FROM Insurance
    GROUP BY tiv_2015
    HAVING COUNT(*) > 1
)
AND (lat, lon) IN (
    SELECT lat, lon
    FROM Insurance
    GROUP BY lat, lon
    HAVING COUNT(*) = 1
);
```
> **Note -** For LC 585, `tiv_2015` must be duplicated, but the **combination `(lat, lon)` must be unique**. Checking `lat NOT IN (...) AND lon NOT IN (...)` separately is incorrect because coordinates can repeat individually while their pair remains unique. Use `NOT EXISTS` with both coordinate conditions, or `GROUP BY lat, lon HAVING COUNT(*) = 1`. Oracle also supports multi-column comparisons using `(lat, lon) IN (subquery)`.

### 43. [Department Top Three Salaries](https://leetcode.com/problems/department-top-three-salaries/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT Department, Employee, Salary
FROM (
    SELECT d.name as Department, e.name as Employee, e.Salary,
    DENSE_RANK() OVER (PARTITION BY d.name ORDER BY e.SALARY DESC) as rn
    FROM Employee e, Department d
    WHERE e.departmentID = d.id
)
where rn <= 3
```

> **Note -** `ROW_NUMBER()` - Assigns different sequential numbers arbitrarily (100, 90, 90, 80) -> 1, 2, 3, 4. `RANK()` - Assigns the same rank (100, 90, 90, 80) -> 1, 2, 2, 4 [Skips subsequent numbers]. `DENSE_RANK()` - Assigns the same rank (100, 90, 90, 80) -> 1, 2, 2, 3

## Subqueries

### 44. [Fix Names in a Table](https://leetcode.com/problems/fix-names-in-a-table/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT user_id, 
    UPPER(SUBSTR(name, 1, 1)) || LOWER(SUBSTR(name, 2)) as name
FROM Users
ORDER BY user_id
```

### 45. [Patients With a Condition](https://leetcode.com/problems/patients-with-a-condition/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT * FROM Patients
WHERE conditions like 'DIAB1%' 
OR conditions like '% DIAB1%'
```

### 46. [Delete Duplicate Emails](https://leetcode.com/problems/delete-duplicate-emails/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
DELETE FROM Person a
WHERE a.email IN (
    Select Distinct b.email
    FROM Person b
    WHERE a.email = b.email
    AND a.id <> b.id
    AND a.id > b.id
)
```

### 47. [Second Highest Salary](https://leetcode.com/problems/second-highest-salary/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT MAX(SALARY) AS SecondHighestSalary FROM Employee
WHERE SALARY NOT IN (
    SELECT MAX(SALARY) FROM EMPLOYEE
)
```

### 48. [Group Sold Products By The Date](https://leetcode.com/problems/group-sold-products-by-the-date/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT TO_CHAR(sell_date, 'YYYY-MM-DD') as sell_date,
    count(distinct(Product)) as num_sold,
    LISTAGG(DISTINCT Product , ',')
        WITHIN GROUP (ORDER BY Product) 
    as products
FROM Activities
GROUP BY sell_date
ORDER BY sell_date
```

> **Note -** Use Oracle's `LISTAGG(column, delimiter) WITHIN GROUP (ORDER BY column)` to concatenate values across multiple rows within a group.

Leetcode is not 19c for Oracle, thus below we have Leetcode friendly

```sql
/* Write your PL/SQL query statement below */
SELECT TO_CHAR(sell_date, 'YYYY-MM-DD') as sell_date,
    count(Product) as num_sold,
    LISTAGG(Product , ',')
        WITHIN GROUP (ORDER BY Product) 
    as products
FROM (
    SELECT DISTINCT Product, sell_date
    FROM Activities
)
GROUP BY sell_date
ORDER BY sell_date
```

### 49. [List the Products Ordered in a Period](https://leetcode.com/problems/list-the-products-ordered-in-a-period/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT p.product_name,
    SUM(o.unit) as unit
FROM Orders o, Products p
WHERE o.product_id = p.product_id
AND order_date between date '2020-02-01' and date '2020-02-29'
GROUP BY p.product_name
HAVING sum(o.unit) >= 100
```


### 50. [Find Users With Valid E-Mails](https://leetcode.com/problems/find-users-with-valid-e-mails/description/?envType=study-plan-v2&envId=top-sql-50)

```sql
/* Write your PL/SQL query statement below */
SELECT * FROM Users
WHERE SUBSTR(mail, -13) = '@leetcode.com'
AND REGEXP_LIKE(SUBSTR(mail, 1, 1), '[A-Za-z]')
AND REGEXP_LIKE(SUBSTR(mail, 1, LENGTH(mail) - 13), '^[A-Za-z0-9_.-]+$')
```

> **Note -** Use Oracle's `REGEXP_LIKE()` to validate strings against a regular expression. Use `^` and `$` to match the beginning and end of the string, `[A-Za-z]` to enforce a starting letter, and `[A-Za-z0-9_.-]*` to allow zero or more valid subsequent characters. Escape a literal period using `\.` because an unescaped period matches any single character. Use `'c'` for case-sensitive matching. Also, `SUBSTR(mail, 1)` returns the entire string, whereas `SUBSTR(mail, 1, 1)` returns only the first character.

> **Note -** `REGEXP_LIKE()` searches for a matching pattern anywhere within a string by default. `[A-Za-z0-9_.-]` checks whether at least one allowed character exists, whereas `^[A-Za-z0-9_.-]+$` validates the entire string. Use `^` and `$` to enforce complete string matching, `+` for one or more occurrences, and `*` for zero or more occurrences.

Easier Solution - 

```sql
SELECT *
FROM Users
WHERE REGEXP_LIKE(
    mail,
    '^[A-Za-z][A-Za-z0-9_.-]*@leetcode\.com$',
    'c'
);
```

> **Note -** `c` meaning case sensitive and `\.` is to delimit period.