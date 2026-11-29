---
number: 119
title: "Majority Element II"
difficulty: Core
topics: [Arrays]
tags: [dsa, arrays]
status: todo
---
# Majority Element II

<span class="badge core">Core</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an integer array `nums` of size `n`, return all elements that appear **more than `n / 3` times**, in increasing order.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 2, 3]`
> **Output:** `[3]`
> **Explanation:** `n / 3 = 1`, and 3 appears twice.

> [!example] Example 2
> **Input:** `nums = [1, 1, 1, 3, 3, 2, 2, 2]`
> **Output:** `[1, 2]`
> **Explanation:** Both 1 and 2 appear 3 times, more than `8 / 3`.

> [!example] Example 3
> **Input:** `nums = [1, 2]`
> **Output:** `[1, 2]`
> **Explanation:** Each appears once, more than `2 / 3`.

## Constraints

- `1 <= n <= 5 · 10^4`
- `-10^9 <= nums[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> At most **two** values can appear more than `n/3` times. Counting each value with a full scan is O(n²).

> [!tip]- Hint 2
> Extended **Boyer-Moore voting**: keep two candidates with counters. A third value cancels one vote from each. Then verify both candidates with a second pass.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for each value v in nums:
>     if v not in result and count of v in nums > n / 3: result.append(v)
> sort result
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> majorityElement(vector<int>& nums) {
>         int n = nums.size();
>         vector<int> res;
>         for (int v : nums)
>             if (find(res.begin(), res.end(), v) == res.end() && count(nums.begin(), nums.end(), v) > n / 3)
>                 res.push_back(v);
>         sort(res.begin(), res.end());
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> c1, c2 = none, cnt1 = cnt2 = 0
> for x in nums:
>     if x == c1: cnt1 += 1
>     else if x == c2: cnt2 += 1
>     else if cnt1 == 0: c1 = x, cnt1 = 1
>     else if cnt2 == 0: c2 = x, cnt2 = 1
>     else: cnt1 -= 1, cnt2 -= 1
> verify c1 and c2 by counting; keep those > n / 3; sort
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> majorityElement(vector<int>& nums) {
>         long long c1 = LLONG_MIN, c2 = LLONG_MIN;
>         int cnt1 = 0, cnt2 = 0;
>         for (int x : nums) {
>             if (x == c1) cnt1++;
>             else if (x == c2) cnt2++;
>             else if (cnt1 == 0) { c1 = x; cnt1 = 1; }
>             else if (cnt2 == 0) { c2 = x; cnt2 = 1; }
>             else { cnt1--; cnt2--; }  // x cancels one vote from each candidate
>         }
>         vector<int> res;
>         for (long long c : {c1, c2}) {
>             if (c == LLONG_MIN) continue;
>             if (count(nums.begin(), nums.end(), (int)c) > (int)nums.size() / 3) res.push_back((int)c);
>         }
>         sort(res.begin(), res.end());
>         res.erase(unique(res.begin(), res.end()), res.end());
>         return res;
>     }
> };
> ```

---
[[118-bellman-ford-algorithm|← Prev]] · [[00-index|All Problems]] · [[120-merge-overlapping-subintervals|Next →]]
