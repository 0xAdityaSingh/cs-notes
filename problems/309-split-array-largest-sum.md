---
number: 309
title: "Split Array - Largest Sum"
difficulty: Pro
topics: [Binary Search, Dynamic Programming]
tags: [dsa, binary-search, dynamic-programming]
status: todo
---
# Split Array - Largest Sum

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given an array `nums` of non-negative integers and an integer `k`, split `nums` into `k` **non-empty contiguous** subarrays so that the **largest subarray sum** is as small as possible. Return that minimised largest sum.

## Examples

> [!example] Example 1
> **Input:** `nums = [7, 2, 5, 10, 8]`, `k = 2`
> **Output:** `18`
> **Explanation:** Split as `[7, 2, 5] | [10, 8]`: sums 14 and 18.

> [!example] Example 2
> **Input:** `nums = [1, 2, 3, 4, 5]`, `k = 2`
> **Output:** `9`
> **Explanation:** `[1, 2, 3] | [4, 5]`: sums 6 and 9.

> [!example] Example 3
> **Input:** `nums = [1, 4, 4]`, `k = 3`
> **Output:** `4`
> **Explanation:** Each element on its own.

## Constraints

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 10^6`
- `1 <= k <= min(50, nums.length)`

## Hints

> [!tip]- Hint 1
> The answer lies between `max(nums)` (each piece holds at least one element) and `sum(nums)` (one piece). Can you check a guess quickly?

> [!tip]- Hint 2
> For a limit `x`, greedily extend the current piece until adding the next number would exceed `x`; count the pieces. If at most `k` pieces are needed, `x` works. Binary search the smallest working `x`.

## Brute Force

> [!note]- Pseudo Code
> ```
> solve(start, k):    // best largest-sum for nums[start..] split into k pieces
>     if k == 1: return sum(nums[start..])
>     best = infinity, sum = 0
>     for end from start to n-k:            // first piece = nums[start..end]
>         sum += nums[end]
>         best = min(best, max(sum, solve(end+1, k-1)))
>     return best
> ```

> [!info] Complexity
> **Time:** `O(n^k) (exponential in k)` · **Space:** `O(k) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     long long solve(vector<int>& nums, int start, int k) {
>         int n = nums.size();
>         if (k == 1) {
>             long long s = 0;
>             for (int i = start; i < n; i++) s += nums[i];
>             return s;
>         }
>         long long best = LLONG_MAX, sum = 0;
>         for (int end = start; end <= n - k; end++) {  // try every end of the first piece
>             sum += nums[end];
>             best = min(best, max(sum, solve(nums, end + 1, k - 1)));
>         }
>         return best;
>     }
> public:
>     int splitArray(vector<int>& nums, int k) { return (int)solve(nums, 0, k); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> pieces(limit): greedily count pieces with sum <= limit
> lo = max(nums), hi = sum(nums)
> while lo < hi:
>     mid = (lo + hi) / 2
>     if pieces(mid) <= k: hi = mid
>     else: lo = mid + 1
> return lo
> ```

> [!info] Complexity
> **Time:** `O(n · log(sum))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int pieces(const vector<int>& nums, long long limit) {
>         int count = 1; long long cur = 0;
>         for (int x : nums) {
>             if (cur + x > limit) { count++; cur = 0; }  // start a new piece
>             cur += x;
>         }
>         return count;
>     }
> public:
>     int splitArray(vector<int>& nums, int k) {
>         long long lo = *max_element(nums.begin(), nums.end()), hi = 0;
>         for (int x : nums) hi += x;
>         while (lo < hi) {
>             long long mid = lo + (hi - lo) / 2;
>             if (pieces(nums, mid) <= k) hi = mid;  // feasible: try smaller
>             else lo = mid + 1;
>         }
>         return (int)lo;
>     }
> };
> ```

---
[[308-best-meeting-point|← Prev]] · [[00-index|All Problems]] · [[310-candy-crush|Next →]]
