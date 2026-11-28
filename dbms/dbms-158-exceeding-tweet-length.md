---
course: DBMS
kind: practice
module: 11
module_name: "Functions (Math and Conditional)"
order: 158
title: "Exceeding Tweet Length"
difficulty: Basic
tags: [dbms, dbms-module-11, sql-practice]
status: todo
---
# Exceeding Tweet Length

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 11: Functions (Math and Conditional)</span>

> [!abstract] Problem
> A tweet is **invalid** if its content has **more than 15 characters**. Find the ids of all invalid tweets.
> - Return `tweet_id` in any order.

## Tables

**tweets**

| column | type | notes |
|---|---|---|
| tweet_id | INT | primary key |
| content | VARCHAR | letters, digits, spaces and punctuation |

## Example

**tweets**

| tweet_id | content |
|---|---|
| 1 | Let us Code |
| 2 | More than fifteen chars are here! |

**Output**

| tweet_id |
|---|
| 2 |

Tweet 1 has 11 characters; tweet 2 has 33.

## Hints

> [!tip]- Hint 1
> You need the number of **characters**, not bytes.

> [!tip]- Hint 2
> Filter with `CHAR_LENGTH(content) > 15`.

## Approach

> [!note]- Approach
> `CHAR_LENGTH` counts characters (LENGTH counts bytes, which over-counts multi-byte characters). Keep the rows where it's greater than 15.
>
> **Time:** O(n · L), one scan reading each string.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> SELECT tweet_id
> FROM tweets
> WHERE CHAR_LENGTH(content) > 15;
> ```

---
[[dbms-157-pattern-matching-with-like|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-159-ctes-and-temporary-tables|Next →]]
