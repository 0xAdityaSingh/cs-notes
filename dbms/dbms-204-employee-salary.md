---
course: DBMS
kind: practice
module: 16
module_name: "Data Modification and Schema Evolution"
order: 204
title: "Employee Salary"
difficulty: Basic
tags: [dbms, dbms-module-16, sql-practice]
status: todo
---
# Employee Salary

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Problem
> HR wants to close pay gaps: every employee whose salary is **below the average salary of their own department** gets a **10% raise**, rounded to 2 decimal places. Everyone else keeps their salary.
>
> Apply the raise, then return all employees with their (possibly updated) salary, ordered by `id`.

## Tables

**employee**

| Column | Type | Notes |
|---|---|---|
| id | INT | Primary key |
| name | VARCHAR(50) | |
| dept_id | INT | |
| salary | DECIMAL(10,2) | |

## Example

**employee** (before)

| id | name | dept_id | salary |
|---|---|---|---|
| 1 | Asha | 10 | 50000.00 |
| 2 | Ravi | 10 | 70000.00 |
| 3 | Meera | 20 | 40000.00 |
| 4 | John | 20 | 42000.00 |
| 5 | Kiran | 20 | 60000.00 |

Department averages: 10 → 60000.00, 20 → 47333.33.

**Output**

| id | name | dept_id | salary |
|---|---|---|---|
| 1 | Asha | 10 | 55000.00 |
| 2 | Ravi | 10 | 70000.00 |
| 3 | Meera | 20 | 44000.00 |
| 4 | John | 20 | 46200.00 |
| 5 | Kiran | 20 | 60000.00 |

## Hints

> [!tip]- Hint 1
> The averages must be computed from the salaries **before** any raise is applied, not while rows are being updated.

> [!tip]- Hint 2
> In MySQL you can't select from `employee` in a subquery of an `UPDATE employee`. Compute the per-department averages in a derived table and `JOIN` the update to it.

## Approach

> [!note]- Approach
> 1. Compute `AVG(salary)` per `dept_id` in a derived table. MySQL materialises it before the update starts, so later raises can't change the averages.
> 2. `UPDATE employee JOIN` that derived table on `dept_id`, and raise the rows where `salary < avg_sal`.
> 3. Select the final table.
>
> A correlated subquery (`WHERE salary < (SELECT AVG(salary) FROM employee WHERE dept_id = e.dept_id)`) is the natural first try, but MySQL rejects it with error 1093.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> UPDATE employee e
> JOIN (
>     SELECT dept_id, AVG(salary) AS avg_sal
>     FROM employee
>     GROUP BY dept_id
> ) d ON d.dept_id = e.dept_id
> SET e.salary = ROUND(e.salary * 1.10, 2)
> WHERE e.salary < d.avg_sal;
>
> SELECT id, name, dept_id, salary
> FROM employee
> ORDER BY id;
> ```

---
[[dbms-203-system-settings|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-205-storage-keys-and-query-performance|Next →]]
