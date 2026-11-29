---
number: 226
title: "Distinct Numbers in Each Subarray"
difficulty: Core
topics: [Arrays, Sliding Window, Hashing]
tags: [dsa, arrays, sliding-window, hashing]
status: todo
---
# Distinct Numbers in Each Subarray

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sliding Window</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an array `nums` and an integer `k`, return an array `ans` where `ans[i]` is the number of **distinct** values in the subarray `nums[i .. i + k - 1]`, for every window of size `k`.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 3, 2, 2, 1, 3]`, `k = 3`
> **Output:** `[3, 2, 2, 2, 3]`
> **Explanation:** Windows: `[1,2,3]`, `[2,3,2]`, `[3,2,2]`, `[2,2,1]`, `[2,1,3]`.

> [!example] Example 2
> **Input:** `nums = [1, 1, 1, 1, 2, 3, 4]`, `k = 4`
> **Output:** `[1, 2, 3, 4]`

> [!example] Example 3
> **Input:** `nums = [5, 5]`, `k = 1`
> **Output:** `[1, 1]`
> **Explanation:** Every window of size 1 has one distinct value.

## Constraints

- `1 <= k <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> Building a set for every window costs O(k) per window.

> [!tip]- Hint 2
> Slide the window and keep a **count map**. Add the entering element, decrement the leaving one, and erase it when its count hits 0. The map's size is the answer for the window.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-k:
>     s = set(nums[i .. i+k-1])
>     ans.append(size of s)
> ```

> [!info] Complexity
> **Time:** `O(n · k)` · **Space:** `O(k)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> distinctNumbers(vector<int>& nums, int k) {
>         vector<int> ans;
>         for (int i = 0; i + k <= (int)nums.size(); i++) {
>             unordered_set<int> s(nums.begin() + i, nums.begin() + i + k);  // rebuilt per window
>             ans.push_back(s.size());
>         }
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = empty hash map
> for i from 0 to n-1:
>     count[nums[i]] += 1
>     if i >= k:
>         count[nums[i-k]] -= 1
>         if count[nums[i-k]] == 0: erase nums[i-k]
>     if i >= k - 1: ans.append(size of count)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> distinctNumbers(vector<int>& nums, int k) {
>         unordered_map<int, int> count;
>         vector<int> ans;
>         for (int i = 0; i < (int)nums.size(); i++) {
>             count[nums[i]]++;
>             if (i >= k && --count[nums[i - k]] == 0) count.erase(nums[i - k]);  // drop the leaving value
>             if (i >= k - 1) ans.push_back(count.size());
>         }
>         return ans;
>     }
> };
> ```

---
[[225-single-number-ii|← Prev]] · [[00-index|All Problems]] · [[227-distinct-subsequences|Next →]]
