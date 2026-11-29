---
number: 296
title: "Highest Occurring Element in an Array"
difficulty: Core
topics: [Hashing, Arrays]
tags: [dsa, hashing, arrays]
status: todo
---
# Highest Occurring Element in an Array

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an integer array `nums`, return the element that occurs **most often**. If several elements share the highest frequency, return the **smallest** of them.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 2, 3, 3, 3]`
> **Output:** `3`
> **Explanation:** 3 appears three times.

> [!example] Example 2
> **Input:** `nums = [4, 4, 5, 5, 6]`
> **Output:** `4`
> **Explanation:** 4 and 5 both appear twice; 4 is smaller.

> [!example] Example 3
> **Input:** `nums = [10, 9, 7]`
> **Output:** `7`
> **Explanation:** All appear once, so the smallest wins.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> For each element you could count its occurrences by scanning the whole array again, which is O(n²).

> [!tip]- Hint 2
> Count every value once in a **hash map**, then pick the value with the highest count, breaking ties by the smaller value.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = none, bestCount = 0
> for i in 0..n-1:
>     count = number of j with nums[j] == nums[i]
>     if count > bestCount or (count == bestCount and nums[i] < best):
>         best = nums[i], bestCount = count
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int mostFrequentElement(vector<int>& nums) {
>         int best = nums[0], bestCount = 0;
>         for (int x : nums) {
>             int count = 0;
>             for (int y : nums) count += (y == x);  // rescan for every element
>             if (count > bestCount || (count == bestCount && x < best)) { best = x; bestCount = count; }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> freq = hash map value -> count
> for x in nums: freq[x] += 1
> best = none, bestCount = 0
> for (value, count) in freq:
>     if count > bestCount or (count == bestCount and value < best):
>         best = value, bestCount = count
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int mostFrequentElement(vector<int>& nums) {
>         unordered_map<int, int> freq;
>         for (int x : nums) freq[x]++;
>         int best = nums[0], bestCount = 0;
>         for (auto& [value, count] : freq)
>             if (count > bestCount || (count == bestCount && value < best)) { best = value; bestCount = count; }
>         return best;
>     }
> };
> ```

---
[[295-word-ladder-ii|← Prev]] · [[00-index|All Problems]] · [[297-capacity-to-ship-packages-within-d-days|Next →]]
