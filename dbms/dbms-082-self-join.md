---
course: DBMS
kind: lesson
module: 9
module_name: "SQL Joins"
order: 82
title: "SELF JOIN"
difficulty: Core
tags: [dbms, dbms-module-9]
status: todo
---
# SELF JOIN

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 9: SQL Joins</span>

> [!abstract] Concept
> A **SELF JOIN** joins a table to **itself**, using two different aliases so each copy can play a different role. It's how you query **hierarchies** stored in one table (employee → manager) or compare rows within the same table (same city, consecutive dates, salary higher than another row).

## Key Points

- Not a separate keyword: it's a normal INNER/LEFT join where both sides are the same table.
- Aliases are mandatory (`e` for employee, `m` for manager).
- Use LEFT JOIN to keep rows with no partner (e.g. the CEO has no manager).
- Common tasks: employee + manager name, employees earning more than their manager, pairs of rows with a shared value.
- Add `a.id < b.id` when finding pairs, to avoid matching a row with itself and listing each pair twice.

## Example

`employees`

| emp_id | name | dept_id | manager_id |
|---|---|---|---|
| 1 | Asha | 10 | NULL |
| 2 | Ravi | 20 | 1 |
| 3 | Meera | NULL | 1 |
| 4 | John | 30 | 2 |

`departments`

| dept_id | dept_name |
|---|---|
| 10 | Engineering |
| 20 | Sales |
| 40 | HR |

Meera has no department, John's department (30) doesn't exist, and nobody works in HR (40).

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.emp_id;
```

| employee | manager |
|---|---|
| Asha | NULL |
| Ravi | Asha |
| Meera | Asha |
| John | Ravi |

```mermaid
flowchart TD
    Asha --> Ravi
    Asha --> Meera
    Ravi --> John
```

## Interview Questions

> [!question]- What is a self join?
> A join of a table with itself, using two aliases so the same table can be treated as two roles, e.g. employee and manager.

> [!question]- Why use a LEFT JOIN when listing employees with their managers?
> To keep employees with no manager (manager_id is NULL, like the CEO); an INNER JOIN would drop them.

> [!question]- How do you list each pair of rows only once in a self join?
> Add a condition like `a.id < b.id`, which excludes self-pairs and the reversed duplicate of each pair.

---
[[dbms-081-implicit-join|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-083-natural-join|Next →]]
