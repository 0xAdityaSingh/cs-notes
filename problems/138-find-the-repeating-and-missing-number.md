---
number: 138
title: "Find the Repeating and Missing Number"
difficulty: Core
topics: [Arrays, Mathematics]
tags: [dsa, arrays, mathematics]
status: todo
---
# Find the Repeating and Missing Number

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> An array `nums` of size `n` should contain every number from `1` to `n` exactly once. Instead, one number `A` appears **twice** and one number `B` is **missing**. Return `[A, B]`.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 5, 4, 1, 1]`
> **Output:** `[1, 2]`
> **Explanation:** 1 appears twice; 2 is missing.

> [!example] Example 2
> **Input:** `nums = [1, 2, 3, 6, 7, 5, 7]`
> **Output:** `[7, 4]`

> [!example] Example 3
> **Input:** `nums = [2, 2]`
> **Output:** `[2, 1]`
> **Explanation:** Smallest case: n = 2.

## Constraints

- `2 <= n <= 10^5`
- `1 <= nums[i] <= n`
- Exactly one value repeats and exactly one is missing.

## Hints

> [!tip]- Hint 1
> Counting how often each value 1..n appears finds both, but a count per value with a nested loop is O(n²).

> [!tip]- Hint 2
> Let `S = sum(nums) − n(n+1)/2 = A − B` and `Q = sumOfSquares(nums) − n(n+1)(2n+1)/6 = A² − B²`. Then `A + B = Q / S`, so you can solve for both. Use 64-bit arithmetic.

## Brute Force

> [!note]- Pseudo Code
> ```
> for v from 1 to n:
>     count = number of times v appears in nums      // O(n) scan
>     if count == 2: A = v
>     if count == 0: B = v
> return [A, B]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> findMissingRepeatingNumbers(vector<int> nums) {
>         int n = nums.size(), A = -1, B = -1;
>         for (int v = 1; v <= n; v++) {
>             int count = 0;
>             for (int x : nums) if (x == v) count++;  // scan for each value
>             if (count == 2) A = v;
>             if (count == 0) B = v;
>         }
>         return {A, B};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> S  = sum(nums) - n(n+1)/2                  // = A - B
> Q  = sum(x²) - n(n+1)(2n+1)/6              // = A² - B²
> AplusB = Q / S
> A = (S + AplusB) / 2; B = A - S
> return [A, B]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> findMissingRepeatingNumbers(vector<int> nums) {
>         long long n = nums.size();
>         long long S = -n * (n + 1) / 2, Q = -n * (n + 1) * (2 * n + 1) / 6;
>         for (int x : nums) { S += x; Q += 1LL * x * x; }
>         long long sum = Q / S;          // A + B, since Q = (A - B)(A + B)
>         long long A = (S + sum) / 2, B = A - S;
>         return {(int)A, (int)B};
>     }
> };
> ```

---
[[137-group-words-by-anagrams|← Prev]] · [[00-index|All Problems]] · [[139-aggressive-cows|Next →]]
