---
number: 218
title: "Count and Say"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Count and Say

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> The **count-and-say** sequence starts with `"1"`. Each next term is produced by reading the previous term aloud: split it into runs of the same digit and, for each run, write the **run length** followed by the **digit**.
>
> Given `n`, return the `n`-th term.

## Examples

> [!example] Example 1
> **Input:** `n = 1`
> **Output:** `"1"`
> **Explanation:** The first term.

> [!example] Example 2
> **Input:** `n = 4`
> **Output:** `"1211"`
> **Explanation:** `1 → 11 → 21 → 1211`: "21" reads as one 2, one 1.

> [!example] Example 3
> **Input:** `n = 5`
> **Output:** `"111221"`
> **Explanation:** "1211" reads as one 1, one 2, two 1s.

## Constraints

- `1 <= n <= 30`

## Hints

> [!tip]- Hint 1
> Each term depends only on the previous one, so build the terms one at a time.

> [!tip]- Hint 2
> To read a term, scan it once with two pointers: extend `j` while `s[j] == s[i]`, append `j - i` and `s[i]`, then jump `i = j`.

## Brute Force

> [!note]- Pseudo Code
> ```
> say(n):
>     if n == 1: return "1"
>     prev = say(n - 1)
>     out = ""
>     for each run of equal digits in prev:
>         out = out + str(run length) + digit     // new string built each time
>     return out
> ```

> [!info] Complexity
> **Time:** `O(n · L) where L is the term length; extra copies from string concatenation` · **Space:** `O(n) recursion + O(L)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string countAndSay(int n) {
>         if (n == 1) return "1";
>         string prev = countAndSay(n - 1), out;
>         for (size_t i = 0; i < prev.size();) {
>             size_t j = i;
>             while (j < prev.size() && prev[j] == prev[i]) j++;
>             out = out + to_string(j - i) + prev[i];  // copies out every time
>             i = j;
>         }
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> cur = "1"
> repeat n - 1 times:
>     next = ""
>     i = 0
>     while i < len(cur):
>         j = i
>         while j < len(cur) and cur[j] == cur[i]: j += 1
>         next += str(j - i); next += cur[i]
>         i = j
>     cur = next
> return cur
> ```

> [!info] Complexity
> **Time:** `O(n · L) where L is the length of the final term` · **Space:** `O(L)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string countAndSay(int n) {
>         string cur = "1";
>         for (int t = 1; t < n; t++) {
>             string next;
>             next.reserve(cur.size() * 2);
>             for (size_t i = 0; i < cur.size();) {
>                 size_t j = i;
>                 while (j < cur.size() && cur[j] == cur[i]) j++;
>                 next += to_string(j - i);  // run length
>                 next += cur[i];            // digit
>                 i = j;
>             }
>             cur.swap(next);
>         }
>         return cur;
>     }
> };
> ```

---
[[217-stock-span-problem|← Prev]] · [[00-index|All Problems]] · [[219-target-sum|Next →]]
