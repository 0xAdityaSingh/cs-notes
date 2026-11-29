---
number: 265
title: "Count Subarrays with Given Sum"
difficulty: Core
topics: [Hashing, Arrays, Prefix Sum]
tags: [dsa, hashing, arrays, prefix-sum]
status: todo
---
# Count Subarrays with Given Sum

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Arrays</span> <span class="badge topic">Prefix Sum</span>

> [!abstract] Problem
> Given an integer array `nums` (values may be negative) and an integer `k`, return the number of **contiguous subarrays** whose sum equals `k`.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 1]`, `k = 2`
> **Output:** `2`
> **Explanation:** `[1,1]` starting at index 0 and at index 1.

> [!example] Example 2
> **Input:** `nums = [1, 2, 3]`, `k = 3`
> **Output:** `2`
> **Explanation:** `[1,2]` and `[3]`.

> [!example] Example 3
> **Input:** `nums = [1, -1, 0]`, `k = 0`
> **Output:** `3`
> **Explanation:** `[1,-1]`, `[1,-1,0]` and `[0]`.

## Constraints

- `1 <= nums.length <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
- `-10^7 <= k <= 10^7`

## Hints

> [!tip]- Hint 1
> Negative numbers rule out a sliding window. Think in **prefix sums**: the subarray `(i, j]` sums to `k` exactly when `prefix[j] - prefix[i] == k`.

> [!tip]- Hint 2
> Walk through the array keeping a **hash map** from prefix sum to how many times it has appeared. At each step add `count[prefix - k]` to the answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     sum = 0
>     for j from i to n-1:
>         sum += nums[j]
>         if sum == k: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int subarraySum(vector<int>& nums, int k) {
>         int n = nums.size(), count = 0;
>         for (int i = 0; i < n; i++) {
>             long long sum = 0;
>             for (int j = i; j < n; j++) {  // every subarray starting at i
>                 sum += nums[j];
>                 count += sum == k;
>             }
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> seen = hash map {0: 1}     // empty prefix
> prefix = 0, count = 0
> for x in nums:
>     prefix += x
>     count += seen[prefix - k]
>     seen[prefix] += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int subarraySum(vector<int>& nums, int k) {
>         unordered_map<long long, int> seen{{0, 1}};
>         long long prefix = 0;
>         int count = 0;
>         for (int x : nums) {
>             prefix += x;
>             auto it = seen.find(prefix - k);  // earlier prefixes that leave exactly k
>             if (it != seen.end()) count += it->second;
>             seen[prefix]++;
>         }
>         return count;
>     }
> };
> ```

---
[[264-best-time-to-buy-and-sell-stock-with-transaction-fees|← Prev]] · [[00-index|All Problems]] · [[266-power-set-bit-manipulation|Next →]]
