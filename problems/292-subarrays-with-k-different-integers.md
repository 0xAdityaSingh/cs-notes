---
number: 292
title: "Subarrays with K Different Integers"
difficulty: Pro
topics: [Arrays, Sliding Window, Hashing]
tags: [dsa, arrays, sliding-window, hashing]
status: todo
---
# Subarrays with K Different Integers

<span class="badge pro">Pro</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sliding Window</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `k`, return the number of **contiguous subarrays** that contain **exactly `k` distinct** integers.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 1, 2, 3]`, `k = 2`
> **Output:** `7`
> **Explanation:** `[1,2]`, `[2,1]`, `[1,2]`, `[2,3]`, `[1,2,1]`, `[2,1,2]`, `[1,2,1,2]`.

> [!example] Example 2
> **Input:** `nums = [1, 2, 1, 3, 4]`, `k = 3`
> **Output:** `3`
> **Explanation:** `[1,2,1,3]`, `[2,1,3]`, `[1,3,4]`.

> [!example] Example 3
> **Input:** `nums = [1, 1, 1]`, `k = 1`
> **Output:** `6`
> **Explanation:** Every subarray has exactly one distinct value.

## Constraints

- `1 <= nums.length <= 2 * 10^4`
- `1 <= nums[i], k <= nums.length`

## Hints

> [!tip]- Hint 1
> Counting subarrays with **exactly** k distinct values directly with a sliding window is awkward, because the window can't decide when to shrink.

> [!tip]- Hint 2
> Counting subarrays with **at most** k distinct values is easy with a window. Then `exactly(k) = atMost(k) − atMost(k − 1)`.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i in 0..n-1:
>     seen = empty set
>     for j in i..n-1:
>         seen.add(nums[j])
>         if seen.size == k: count += 1
>         if seen.size > k: break
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int subarraysWithKDistinct(vector<int>& nums, int k) {
>         int n = nums.size(), count = 0;
>         for (int i = 0; i < n; i++) {
>             unordered_set<int> seen;
>             for (int j = i; j < n; j++) {
>                 seen.insert(nums[j]);
>                 if ((int)seen.size() == k) count++;
>                 else if ((int)seen.size() > k) break;  // only grows from here
>             }
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> atMost(k):
>     freq = map, left = 0, total = 0
>     for right in 0..n-1:
>         freq[nums[right]] += 1
>         while freq has more than k keys:
>             freq[nums[left]] -= 1; drop it if 0; left += 1
>         total += right - left + 1      // subarrays ending at right
>     return total
> return atMost(k) - atMost(k - 1)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int atMost(const vector<int>& nums, int k) {
>         unordered_map<int, int> freq;
>         int left = 0, total = 0;
>         for (int right = 0; right < (int)nums.size(); right++) {
>             freq[nums[right]]++;
>             while ((int)freq.size() > k) {
>                 if (--freq[nums[left]] == 0) freq.erase(nums[left]);
>                 left++;
>             }
>             total += right - left + 1;  // every start in [left, right] works
>         }
>         return total;
>     }
> public:
>     int subarraysWithKDistinct(vector<int>& nums, int k) {
>         return atMost(nums, k) - atMost(nums, k - 1);
>     }
> };
> ```

---
[[291-max-stack|← Prev]] · [[00-index|All Problems]] · [[293-wildcard-matching|Next →]]
