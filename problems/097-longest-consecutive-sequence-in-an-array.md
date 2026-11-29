---
number: 97
title: "Longest Consecutive Sequence in an Array"
difficulty: Core
topics: [Hashing, Arrays]
tags: [dsa, hashing, arrays]
status: todo
---
# Longest Consecutive Sequence in an Array

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an unsorted integer array `nums`, return the length of the **longest run of consecutive integers** that can be formed from its elements (e.g. `4, 5, 6, 7`).
> - Elements don't need to be adjacent in the array.
> - Duplicates count once.

## Examples

> [!example] Example 1
> **Input:** `nums = [100, 4, 200, 1, 3, 2]`
> **Output:** `4`
> **Explanation:** `1, 2, 3, 4`.

> [!example] Example 2
> **Input:** `nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]`
> **Output:** `9`
> **Explanation:** `0` through `8`.

> [!example] Example 3
> **Input:** `nums = []`
> **Output:** `0`
> **Explanation:** No elements, no sequence.

## Constraints

- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> For each number `x`, you could count how far `x + 1, x + 2, ...` keep appearing. Checking membership by scanning the array is what makes that slow.

> [!tip]- Hint 2
> Put everything in a **hash set**. Only start counting from numbers that begin a run, i.e. `x - 1` isn't in the set; then each number is visited a constant number of times.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for x in nums:
>     len = 1
>     while linear_search(nums, x + len): len += 1
>     best = max(best, len)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²) per run length, O(n³) worst case` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool contains(const vector<int>& nums, long long v) {
>         for (int x : nums) if (x == v) return true;  // linear scan
>         return false;
>     }
> public:
>     int longestConsecutive(vector<int>& nums) {
>         int best = 0;
>         for (int x : nums) {
>             int len = 1;
>             while (contains(nums, (long long)x + len)) len++;
>             best = max(best, len);
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> set = all elements
> best = 0
> for x in set:
>     if x - 1 in set: continue           // not the start of a run
>     len = 1
>     while x + len in set: len += 1
>     best = max(best, len)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n) average` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestConsecutive(vector<int>& nums) {
>         unordered_set<long long> s(nums.begin(), nums.end());
>         int best = 0;
>         for (long long x : s) {
>             if (s.count(x - 1)) continue;  // only start from the smallest number of a run
>             int len = 1;
>             while (s.count(x + len)) len++;
>             best = max(best, len);
>         }
>         return best;
>     }
> };
> ```

---
[[096-maximum-width-of-bt|← Prev]] · [[00-index|All Problems]] · [[098-top-k-frequent-elements|Next →]]
