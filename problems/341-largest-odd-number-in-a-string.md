---
number: 341
title: "Largest Odd Number in a String"
difficulty: Core
topics: [Strings, Greedy Algorithms]
tags: [dsa, strings, greedy-algorithms]
status: todo
---
# Largest Odd Number in a String

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> You're given a string `num` representing a large integer. Return the **largest-valued odd integer** that is a non-empty **substring** of `num`, as a string, or `""` if no odd integer exists.

## Examples

> [!example] Example 1
> **Input:** `num = "52"`
> **Output:** `"5"`
> **Explanation:** Substrings are `"5"`, `"2"`, `"52"`; only `"5"` is odd.

> [!example] Example 2
> **Input:** `num = "4206"`
> **Output:** `""`
> **Explanation:** Every digit is even, so no substring is odd.

> [!example] Example 3
> **Input:** `num = "35427"`
> **Output:** `"35427"`
> **Explanation:** The whole number is already odd.

## Constraints

- `1 <= num.length <= 10^5`
- `num` contains only digits and has no leading zeros.

## Hints

> [!tip]- Hint 1
> A number is odd exactly when its **last digit** is odd. And among substrings, longer ones that start at index 0 are larger.

> [!tip]- Hint 2
> The answer is the prefix of `num` ending at the **rightmost odd digit**. Scan from the right.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = ""
> for each substring num[i..j]:
>     if num[j] is odd and value(num[i..j]) > value(best):
>         best = num[i..j]
> return best
> (compare values by stripping leading zeros, then length, then lexicographically)
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     // true if a > b as integers (both digit strings)
>     bool bigger(string a, string b) {
>         a.erase(0, min(a.find_first_not_of('0'), a.size()));
>         b.erase(0, min(b.find_first_not_of('0'), b.size()));
>         if (a.size() != b.size()) return a.size() > b.size();
>         return a > b;
>     }
> public:
>     string largestOddNumber(string num) {
>         string best = "";
>         int n = num.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i; j < n; j++)
>                 if ((num[j] - '0') % 2 == 1) {
>                     string sub = num.substr(i, j - i + 1);
>                     if (best.empty() || bigger(sub, best)) best = sub;
>                 }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> for i from n-1 down to 0:
>     if num[i] is odd: return num[0..i]
> return ""
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) extra (O(n) for the returned string)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string largestOddNumber(string num) {
>         for (int i = (int)num.size() - 1; i >= 0; i--)
>             if ((num[i] - '0') % 2 == 1) return num.substr(0, i + 1);  // longest prefix ending in odd
>         return "";
>     }
> };
> ```

---
[[340-find-the-smallest-divisor|← Prev]] · [[00-index|All Problems]] · [[342-count-number-of-nice-subarrays|Next →]]
