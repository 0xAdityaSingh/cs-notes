---
number: 348
title: "Maximum Size Subarray Sum Equals k"
difficulty: Core
topics: [Hashing, Prefix Sum]
tags: [dsa, hashing, prefix-sum]
status: todo
---
# Maximum Size Subarray Sum Equals k

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Prefix Sum</span>

> [!abstract] Problem
> Given an integer array `nums` (which may contain negatives) and an integer `k`, return the **length of the longest** contiguous subarray whose sum equals `k`, or `0` if none exists.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, -1, 5, -2, 3]`, `k = 3`
> **Output:** `4`
> **Explanation:** `[1, -1, 5, -2]` sums to 3.

> [!example] Example 2
> **Input:** `nums = [-2, -1, 2, 1]`, `k = 1`
> **Output:** `2`
> **Explanation:** `[-1, 2]` sums to 1.

> [!example] Example 3
> **Input:** `nums = [1, 2, 3]`, `k = 10`
> **Output:** `0`
> **Explanation:** No subarray reaches 10.

## Constraints

- `1 <= nums.length <= 2 * 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `-10^9 <= k <= 10^9`

## Hints

> [!tip]- Hint 1
> With negatives, a sliding window doesn't work: growing the window can make the sum go down. Think in **prefix sums**: `sum(i..j) = prefix[j+1] - prefix[i]`.

> [!tip]- Hint 2
> Store the **earliest** index where each prefix sum appears. At index `j` with prefix `p`, if `p - k` was seen at index `i`, the subarray after `i` has sum `k`, with length `j - i`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     sum = 0
>     for j from i to n-1:
>         sum += nums[j]
>         if sum == k: best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxSubArrayLen(vector<int>& nums, int k) {
>         int n = nums.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             long long sum = 0;
>             for (int j = i; j < n; j++) {
>                 sum += nums[j];
>                 if (sum == k) best = max(best, j - i + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> first = map {0: -1}           // prefix sum -> earliest index
> sum = 0, best = 0
> for j from 0 to n-1:
>     sum += nums[j]
>     if sum - k in first: best = max(best, j - first[sum - k])
>     if sum not in first: first[sum] = j
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxSubArrayLen(vector<int>& nums, int k) {
>         unordered_map<long long, int> first = {{0, -1}};  // earliest index for each prefix sum
>         long long sum = 0;
>         int best = 0;
>         for (int j = 0; j < (int)nums.size(); j++) {
>             sum += nums[j];
>             auto it = first.find(sum - k);
>             if (it != first.end()) best = max(best, j - it->second);
>             first.emplace(sum, j);  // keeps the earliest index only
>         }
>         return best;
>     }
> };
> ```

---
[[347-number-of-distinct-islands|← Prev]] · [[00-index|All Problems]] · [[349-palindrome-permutation|Next →]]
