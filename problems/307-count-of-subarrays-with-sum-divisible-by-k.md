---
number: 307
title: "Count of Subarrays with Sum Divisible by K"
difficulty: Core
topics: [Hashing, Prefix Sum]
tags: [dsa, hashing, prefix-sum]
status: todo
---
# Count of Subarrays with Sum Divisible by K

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Prefix Sum</span>

> [!abstract] Problem
> Given an integer array `nums` (values may be negative) and an integer `k`, return the number of non-empty **contiguous subarrays** whose sum is divisible by `k`.

## Examples

> [!example] Example 1
> **Input:** `nums = [4, 5, 0, -2, -3, 1]`, `k = 5`
> **Output:** `7`
> **Explanation:** `[5]`, `[5,0]`, `[5,0,-2,-3]`, `[0]`, `[0,-2,-3]`, `[-2,-3]`, `[4,5,0,-2,-3,1]`.

> [!example] Example 2
> **Input:** `nums = [5]`, `k = 9`
> **Output:** `0`

> [!example] Example 3
> **Input:** `nums = [-1, 2, 9]`, `k = 2`
> **Output:** `2`
> **Explanation:** `[2]` and `[-1, 2, 9]` (sum 10). Negative numbers must be handled carefully.

## Constraints

- `1 <= nums.length <= 3 * 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `2 <= k <= 10^4`

## Hints

> [!tip]- Hint 1
> `sum(i..j)` is divisible by `k` exactly when the prefix sums before `i` and through `j` have the **same remainder** mod `k`.

> [!tip]- Hint 2
> Count prefix remainders in a hash map (start with remainder 0 seen once). In C++, `%` can be negative, so normalise with `((p % k) + k) % k`.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     sum = 0
>     for j from i to n-1:
>         sum += nums[j]
>         if sum % k == 0: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int subarraysDivByK(vector<int>& nums, int k) {
>         int n = nums.size(), count = 0;
>         for (int i = 0; i < n; i++) {
>             int sum = 0;
>             for (int j = i; j < n; j++) {  // every subarray starting at i
>                 sum += nums[j];
>                 if (sum % k == 0) count++;
>             }
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> seen = array of k zeros; seen[0] = 1    // empty prefix
> prefix = 0, count = 0
> for x in nums:
>     prefix = ((prefix + x) mod k + k) mod k
>     count += seen[prefix]
>     seen[prefix] += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n + k)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int subarraysDivByK(vector<int>& nums, int k) {
>         vector<int> seen(k, 0);
>         seen[0] = 1;  // the empty prefix
>         int prefix = 0, count = 0;
>         for (int x : nums) {
>             prefix = ((prefix + x) % k + k) % k;  // keep the remainder non-negative
>             count += seen[prefix];               // pair with every earlier equal remainder
>             seen[prefix]++;
>         }
>         return count;
>     }
> };
> ```

---
[[306-longest-string-chain|← Prev]] · [[00-index|All Problems]] · [[308-best-meeting-point|Next →]]
