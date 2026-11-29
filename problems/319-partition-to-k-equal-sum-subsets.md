---
number: 319
title: "Partition to K Equal Sum Subsets"
difficulty: Core
topics: [Recursion & Backtracking, Bit Manipulation, Dynamic Programming]
tags: [dsa, recursion-backtracking, bit-manipulation, dynamic-programming]
status: todo
---
# Partition to K Equal Sum Subsets

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Bit Manipulation</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `k`, return `true` if `nums` can be divided into `k` **non-empty subsets** whose sums are all **equal**. Every element must be used exactly once.

## Examples

> [!example] Example 1
> **Input:** `nums = [4, 3, 2, 3, 5, 2, 1]`, `k = 4`
> **Output:** `true`
> **Explanation:** `[5]`, `[1, 4]`, `[2, 3]`, `[2, 3]` all sum to 5.

> [!example] Example 2
> **Input:** `nums = [1, 2, 3, 4]`, `k = 3`
> **Output:** `false`
> **Explanation:** The total 10 isn't divisible by 3.

> [!example] Example 3
> **Input:** `nums = [2, 2, 2, 2, 3, 4, 5]`, `k = 4`
> **Output:** `false`
> **Explanation:** Total 20, so each subset needs 5, but no subset containing a 2 can reach exactly 5 with the rest.

## Constraints

- `1 <= k <= nums.length <= 16`
- `1 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> If `sum % k != 0` or any number is larger than `sum / k`, the answer is immediately false.

> [!tip]- Hint 2
> With `n <= 16`, describe progress as a **bitmask of used numbers**. `fill[mask] = (sum of used numbers) % target`; from a reachable `mask`, you may add any unused number that fits in the current bucket. Answer = whether the full mask is reachable.

## Brute Force

> [!note]- Pseudo Code
> ```
> target = sum / k (fail fast if not divisible)
> place(i, buckets):
>     if i == n: return all buckets == target
>     for each bucket b:
>         if buckets[b] + nums[i] <= target:
>             buckets[b] += nums[i]
>             if place(i + 1, buckets): return true
>             buckets[b] -= nums[i]
>     return false
> return place(0, k zeros)
> ```

> [!info] Complexity
> **Time:** `O(k^n)` · **Space:** `O(n + k)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool place(int i, vector<int>& nums, vector<int>& buckets, int target) {
>         if (i == (int)nums.size()) {
>             for (int b : buckets) if (b != target) return false;
>             return true;
>         }
>         for (int& b : buckets) {  // try nums[i] in every bucket
>             if (b + nums[i] > target) continue;
>             b += nums[i];
>             if (place(i + 1, nums, buckets, target)) return true;
>             b -= nums[i];
>         }
>         return false;
>     }
> public:
>     bool canPartitionKSubsets(vector<int>& nums, int k) {
>         int sum = 0;
>         for (int x : nums) sum += x;
>         if (sum % k) return false;
>         vector<int> buckets(k, 0);
>         return place(0, nums, buckets, sum / k);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> target = sum / k; if not divisible or max > target: return false
> fill = array of size 2^n, all -1; fill[0] = 0
> for mask from 0 to 2^n - 1:
>     if fill[mask] == -1: continue
>     for each i not in mask:
>         if fill[mask] + nums[i] <= target:
>             fill[mask | 1<<i] = (fill[mask] + nums[i]) % target
> return fill[2^n - 1] == 0
> ```

> [!info] Complexity
> **Time:** `O(n · 2^n)` · **Space:** `O(2^n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canPartitionKSubsets(vector<int>& nums, int k) {
>         int n = nums.size(), sum = 0;
>         for (int x : nums) sum += x;
>         if (sum % k) return false;
>         int target = sum / k;
>         if (*max_element(nums.begin(), nums.end()) > target) return false;
>         vector<int> fill(1 << n, -1);  // fill[mask] = amount in the current (partial) bucket
>         fill[0] = 0;
>         for (int mask = 0; mask < (1 << n); mask++) {
>             if (fill[mask] < 0) continue;
>             for (int i = 0; i < n; i++) {
>                 if (mask >> i & 1) continue;
>                 int next = mask | (1 << i);
>                 if (fill[next] < 0 && fill[mask] + nums[i] <= target)
>                     fill[next] = (fill[mask] + nums[i]) % target;  // a full bucket wraps to 0
>             }
>         }
>         return fill[(1 << n) - 1] == 0;
>     }
> };
> ```

---
[[318-lowest-common-ancestor-of-a-binary-tree-iii|← Prev]] · [[00-index|All Problems]] · [[320-dot-product-of-two-sparse-vectors|Next →]]
