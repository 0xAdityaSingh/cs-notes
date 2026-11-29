---
number: 200
title: "Permutation Sequence"
difficulty: Pro
topics: [Recursion & Backtracking, Mathematics]
tags: [dsa, recursion-backtracking, mathematics]
status: todo
---
# Permutation Sequence

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> The numbers `1` to `n` have `n!` permutations. Listed in lexicographic order, return the **`k`-th** one (1-indexed) as a string.

## Examples

> [!example] Example 1
> **Input:** `n = 3`, `k = 3`
> **Output:** `"213"`
> **Explanation:** Order: `123, 132, 213, 231, 312, 321`.

> [!example] Example 2
> **Input:** `n = 4`, `k = 9`
> **Output:** `"2314"`

> [!example] Example 3
> **Input:** `n = 3`, `k = 1`
> **Output:** `"123"`
> **Explanation:** The first permutation is sorted.

## Constraints

- `1 <= n <= 9`
- `1 <= k <= n!`

## Hints

> [!tip]- Hint 1
> You could step through permutations in order `k - 1` times with `next_permutation`.

> [!tip]- Hint 2
> Each choice of first digit covers `(n-1)!` permutations, so the first digit is the `(k-1) / (n-1)!`-th unused number. Repeat with `k = (k-1) % (n-1)! + 1`.

## Brute Force

> [!note]- Pseudo Code
> ```
> s = "12...n"
> repeat k - 1 times: s = next permutation of s
> return s
> ```

> [!info] Complexity
> **Time:** `O(k · n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string getPermutation(int n, int k) {
>         string s;
>         for (int i = 1; i <= n; i++) s += char('0' + i);
>         for (int i = 1; i < k; i++) next_permutation(s.begin(), s.end());  // walk forward one at a time
>         return s;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> nums = [1..n], fact = (n-1)!
> k = k - 1
> for i from n down to 1:
>     idx = k / fact
>     append nums[idx]; remove it from nums
>     k = k % fact
>     if i > 1: fact = fact / (i - 1)
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string getPermutation(int n, int k) {
>         vector<int> nums;
>         int fact = 1;
>         for (int i = 1; i <= n; i++) { nums.push_back(i); if (i < n) fact *= i; }  // fact = (n-1)!
>         k--;  // 0-indexed rank
>         string out;
>         for (int i = n; i >= 1; i--) {
>             int idx = k / fact;  // each leading digit covers `fact` permutations
>             out += char('0' + nums[idx]);
>             nums.erase(nums.begin() + idx);
>             k %= fact;
>             if (i > 1) fact /= (i - 1);
>         }
>         return out;
>     }
> };
> ```

---
[[199-super-egg-drop|← Prev]] · [[00-index|All Problems]] · [[201-topological-sort-or-kahns-algorithm|Next →]]
