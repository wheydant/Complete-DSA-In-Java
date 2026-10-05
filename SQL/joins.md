Yes. The easiest way to learn Oracle's old `(+)` join syntax is to use **one common dataset** and see exactly which rows survive for each join type.

Assume these two tables throughout:

### Common input

**TableA — `employees_a`**

| key | A_value |
| --: | ------- |
|   1 | A1      |
|   2 | A2      |
|   3 | A3      |
|   5 | A5      |

**TableB — `employees_b`**

| key | B_value |
| --: | ------- |
|   2 | B2      |
|   3 | B3      |
|   4 | B4      |
|   6 | B6      |

So visually:

```text
Only A          Match           Only B
------          -----           ------
1               2               4
5               3               6
```

The key rule for Oracle's legacy syntax is:

> **Put `(+)` on the optional/missing side.**

So:

```text
LEFT JOIN  → a.key = b.key(+)
RIGHT JOIN → a.key(+) = b.key
```

---

# 1. INNER JOIN

Return only rows that exist in **both A and B**.

### Traditional / ANSI

```sql
SELECT a.key, a.a_value, b.b_value
FROM tableA a
INNER JOIN tableB b
    ON a.key = b.key;
```

### Oracle old-style

```sql
SELECT a.key, a.a_value, b.b_value
FROM tableA a, tableB b
WHERE a.key = b.key;
```

### Output

| key | A_value | B_value |
| --: | ------- | ------- |
|   2 | A2      | B2      |
|   3 | A3      | B3      |

```text
A        B
 ┌───────┐
 │   ███ │
 │   ███ │
 └───────┘
     ↑
 intersection only
```

---

# 2. LEFT OUTER JOIN — Left Inclusive

Meaning:

> **Everything from A + matching rows from B**

### Traditional / ANSI

```sql
SELECT a.key, a.a_value, b.b_value
FROM tableA a
LEFT OUTER JOIN tableB b
    ON a.key = b.key;
```

### Oracle old-style

```sql
SELECT a.key, a.a_value, b.b_value
FROM tableA a, tableB b
WHERE a.key = b.key(+);
```

Notice `(+)` is on **B**, because B is allowed to be missing.

### Output

| key | A_value | B_value |
| --: | ------- | ------- |
|   1 | A1      | NULL    |
|   2 | A2      | B2      |
|   3 | A3      | B3      |
|   5 | A5      | NULL    |

Conceptually:

```text
A                    B
┌─────────────────┐
│ 1               │
│ 2 ←─────────────┼── 2
│ 3 ←─────────────┼── 3
│ 5               │
└─────────────────┘

Keep ALL A rows.
```

---

# 3. LEFT EXCLUSIVE / LEFT ANTI JOIN

Meaning:

> Rows that exist in **A but NOT B**

There isn't a dedicated `LEFT EXCLUSIVE JOIN` SQL keyword. We perform a left join and then remove the matches.

### Traditional / ANSI

```sql
SELECT a.key, a.a_value
FROM tableA a
LEFT OUTER JOIN tableB b
    ON a.key = b.key
WHERE b.key IS NULL;
```

### Oracle old-style

```sql
SELECT a.key, a.a_value
FROM tableA a, tableB b
WHERE a.key = b.key(+)
  AND b.key IS NULL;
```

### Output

| key | A_value |
| --: | ------- |
|   1 | A1      |
|   5 | A5      |

Why?

```text
A        B

1        ← no match → KEEP

2 ────── 2          → remove
3 ────── 3          → remove

5        ← no match → KEEP

         4
         6
```

So:

```text
LEFT EXCLUSIVE = LEFT JOIN + WHERE right.key IS NULL
```

---

# 4. RIGHT OUTER JOIN — Right Inclusive

Meaning:

> **Everything from B + matching rows from A**

### Traditional / ANSI

```sql
SELECT b.key, a.a_value, b.b_value
FROM tableA a
RIGHT OUTER JOIN tableB b
    ON a.key = b.key;
```

### Oracle old-style

```sql
SELECT b.key, a.a_value, b.b_value
FROM tableA a, tableB b
WHERE a.key(+) = b.key;
```

This time `(+)` is on **A**, because A is allowed to be missing.

### Output

| key | A_value | B_value |
| --: | ------- | ------- |
|   2 | A2      | B2      |
|   3 | A3      | B3      |
|   4 | NULL    | B4      |
|   6 | NULL    | B6      |

Mnemonic:

```text
LEFT JOIN
A must survive
B may be missing

a.key = b.key(+)
          ↑
       optional


RIGHT JOIN
B must survive
A may be missing

a.key(+) = b.key
     ↑
 optional
```

---

# 5. RIGHT EXCLUSIVE / RIGHT ANTI JOIN

Meaning:

> Rows that exist in **B but NOT A**

### Traditional / ANSI

```sql
SELECT b.key, b.b_value
FROM tableA a
RIGHT OUTER JOIN tableB b
    ON a.key = b.key
WHERE a.key IS NULL;
```

### Oracle old-style

```sql
SELECT b.key, b.b_value
FROM tableA a, tableB b
WHERE a.key(+) = b.key
  AND a.key IS NULL;
```

### Output

| key | B_value |
| --: | ------- |
|   4 | B4      |
|   6 | B6      |

So:

```text
RIGHT EXCLUSIVE = RIGHT JOIN + WHERE left.key IS NULL
```

---

# 6. FULL OUTER JOIN — Full Outer Inclusive

Meaning:

> **Everything from A + everything from B**

Matched rows are combined; unmatched rows from either side are preserved.

### Traditional / ANSI

```sql
SELECT COALESCE(a.key, b.key) AS key,
       a.a_value,
       b.b_value
FROM tableA a
FULL OUTER JOIN tableB b
    ON a.key = b.key;
```

### Output

| key | A_value | B_value |
| --: | ------- | ------- |
|   1 | A1      | NULL    |
|   2 | A2      | B2      |
|   3 | A3      | B3      |
|   4 | NULL    | B4      |
|   5 | A5      | NULL    |
|   6 | NULL    | B6      |

### Oracle `(+)` syntax

This is an important exception:

**Oracle's legacy `(+)` operator cannot directly express a FULL OUTER JOIN.**

You cannot do:

```sql
-- ❌ INVALID
WHERE a.key(+) = b.key(+)
```

Instead, emulate it with `UNION ALL`:

```sql
SELECT a.key,
       a.a_value,
       b.b_value
FROM tableA a, tableB b
WHERE a.key = b.key(+)

UNION ALL

SELECT b.key,
       a.a_value,
       b.b_value
FROM tableA a, tableB b
WHERE a.key(+) = b.key
  AND a.key IS NULL;
```

The first query gives:

```text
A + intersection
```

The second gives:

```text
B-only
```

Together:

```text
(A + intersection) + B-only
              =
          A ∪ B
```

---

# 7. FULL OUTER EXCLUSIVE

Meaning:

> Rows that exist in **only one table**, excluding the intersection.

In our example:

```text
A only: 1, 5
B only: 4, 6

Matches 2, 3 are excluded.
```

### Traditional / ANSI

```sql
SELECT COALESCE(a.key, b.key) AS key,
       a.a_value,
       b.b_value
FROM tableA a
FULL OUTER JOIN tableB b
    ON a.key = b.key
WHERE a.key IS NULL
   OR b.key IS NULL;
```

### Output

| key | A_value | B_value |
| --: | ------- | ------- |
|   1 | A1      | NULL    |
|   4 | NULL    | B4      |
|   5 | A5      | NULL    |
|   6 | NULL    | B6      |

### Oracle old-style

Again, `(+)` cannot directly perform a full outer join, so combine the two anti-joins:

```sql
SELECT a.key,
       a.a_value,
       b.b_value
FROM tableA a, tableB b
WHERE a.key = b.key(+)
  AND b.key IS NULL

UNION ALL

SELECT b.key,
       a.a_value,
       b.b_value
FROM tableA a, tableB b
WHERE a.key(+) = b.key
  AND a.key IS NULL;
```

---

# Cheat Sheet

Using:

```text
A = left table
B = right table
```

| Join                | ANSI / Traditional                                         | Oracle `(+)`                                        |
| ------------------- | ---------------------------------------------------------- | --------------------------------------------------- |
| **Inner**           | `A INNER JOIN B ON a.key = b.key`                          | `A, B WHERE a.key = b.key`                          |
| **Left Inclusive**  | `A LEFT JOIN B ON a.key = b.key`                           | `A, B WHERE a.key = b.key(+)`                       |
| **Left Exclusive**  | `LEFT JOIN ... WHERE b.key IS NULL`                        | `a.key = b.key(+) AND b.key IS NULL`                |
| **Right Inclusive** | `A RIGHT JOIN B ON a.key = b.key`                          | `A, B WHERE a.key(+) = b.key`                       |
| **Right Exclusive** | `RIGHT JOIN ... WHERE a.key IS NULL`                       | `a.key(+) = b.key AND a.key IS NULL`                |
| **Full Inclusive**  | `A FULL OUTER JOIN B`                                      | Cannot directly use `(+)`; emulate with `UNION ALL` |
| **Full Exclusive**  | `FULL OUTER JOIN ... WHERE a.key IS NULL OR b.key IS NULL` | Two anti-joins + `UNION ALL`                        |

## The `(+)` rule worth memorizing

Don't think of `(+)` as meaning **left** or **right**.

Think:

```text
(+) = "this table is optional"
```

Therefore:

```sql
-- Keep every A
WHERE a.key = b.key(+)
                  ↑
              B optional
```

```sql
-- Keep every B
WHERE a.key(+) = b.key
           ↑
       A optional
```

And there is **no**:

```sql
a.key(+) = b.key(+)
```

because legacy `(+)` doesn't support full outer joins.

One practical note: ANSI `JOIN ... ON ...` is the modern and recommended Oracle syntax. The `(+)` form is mainly useful when you're reading or maintaining older Oracle SQL.
