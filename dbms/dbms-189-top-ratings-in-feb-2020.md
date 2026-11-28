---
course: DBMS
kind: practice
module: 14
module_name: "Window Functions"
order: 189
title: "Top Ratings in Feb 2020"
difficulty: Core
tags: [dbms, dbms-module-14, sql-practice]
status: todo
---
# Top Ratings in Feb 2020

<span class="badge core">Core</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 14: Window Functions</span>

> [!abstract] Problem
> Using `movie_rating`, return two rows in a single column `results`:
> 1. The **user** who rated the **most movies** (ties → lexicographically smallest name).
> 2. The **movie** with the **highest average rating in February 2020** (ties → lexicographically smallest title).

## Tables

**movies**

| column | type | notes |
|---|---|---|
| movie_id | INT | primary key |
| title | VARCHAR | |

**users**

| column | type | notes |
|---|---|---|
| user_id | INT | primary key |
| name | VARCHAR | |

**movie_rating**

| column | type | notes |
|---|---|---|
| movie_id | INT | |
| user_id | INT | |
| rating | INT | 1–5 |
| created_at | DATE | |

## Example

**Input:** movies

| movie_id | title |
|---|---|
| 1 | Avengers |
| 2 | Frozen 2 |
| 3 | Joker |

**users**

| user_id | name |
|---|---|
| 1 | Daniel |
| 2 | Monica |
| 3 | Maria |
| 4 | James |

**movie_rating**

| movie_id | user_id | rating | created_at |
|---|---|---|---|
| 1 | 1 | 3 | 2020-01-12 |
| 1 | 2 | 4 | 2020-02-11 |
| 1 | 3 | 2 | 2020-02-12 |
| 1 | 4 | 1 | 2020-01-01 |
| 2 | 1 | 5 | 2020-02-17 |
| 2 | 2 | 2 | 2020-02-01 |
| 2 | 3 | 2 | 2020-03-01 |
| 3 | 1 | 3 | 2020-02-22 |
| 3 | 2 | 4 | 2020-02-25 |

**Output:**

| results |
|---|
| Daniel |
| Frozen 2 |

Daniel and Monica each rated 3 movies → Daniel (alphabetical). February averages: Avengers 3.0, Frozen 2 3.5, Joker 3.5 → Frozen 2.

## Hints

> [!tip]- Hint 1
> Solve the two questions separately and glue them with `UNION ALL`.

> [!tip]- Hint 2
> Rank with `ROW_NUMBER() OVER (ORDER BY cnt DESC, name)` (and `avg DESC, title`) so ties fall to the alphabetical choice, then keep rank 1.

## Approach

> [!note]- Approach
> 1. Count ratings per user, rank by count descending then name, take rank 1.
> 2. Average February 2020 ratings per movie, rank by average descending then title, take rank 1.
> 3. `UNION ALL` the two single-row results. Wrapping each in a derived table keeps the ranking logic independent.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> (SELECT name AS results
>  FROM (SELECT u.name, ROW_NUMBER() OVER (ORDER BY COUNT(*) DESC, u.name) AS rn
>        FROM movie_rating r JOIN users u ON u.user_id = r.user_id
>        GROUP BY u.user_id, u.name) a
>  WHERE rn = 1)
> UNION ALL
> (SELECT title AS results
>  FROM (SELECT m.title, ROW_NUMBER() OVER (ORDER BY AVG(r.rating) DESC, m.title) AS rn
>        FROM movie_rating r JOIN movies m ON m.movie_id = r.movie_id
>        WHERE r.created_at BETWEEN '2020-02-01' AND '2020-02-29'
>        GROUP BY m.movie_id, m.title) b
>  WHERE rn = 1);
> ```

---
[[dbms-188-top-3-salaries-per-department|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-190-find-continuous-ranges-in-logs|Next →]]
