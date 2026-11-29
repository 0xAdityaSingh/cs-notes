---
number: 83
title: "Majority Element-I"
difficulty: Core
topics: [Arrays, Hashing]
tags: [dsa, arrays, hashing]
status: todo
---
# Majority Element-I

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an array `nums` of size `n`, return the **majority element**: the element that appears **more than ⌊n / 2⌋ times**. A majority element is guaranteed to exist.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 2, 3]`
> **Output:** `3`
> **Explanation:** `3` appears 2 times > ⌊3/2⌋ = 1.

> [!example] Example 2
> **Input:** `nums = [2, 2, 1, 1, 1, 2, 2]`
> **Output:** `2`
> **Explanation:** `2` appears 4 times > 3.

> [!example] Example 3
> **Input:** `nums = [7]`
> **Output:** `7`
> **Explanation:** A single element is the majority.

## Constraints

- `1 <= n <= 10^5`
- `-10^9 <= nums[i] <= 10^9`
- The majority element always exists.

## Hints

> [!tip]- Hint 1
> Counting how often each value appears works, either with nested loops or a hash map.

> [!tip]- Hint 2
> **Boyer-Moore voting:** keep a candidate and a counter. Matching values add a vote, others cancel one. The majority outnumbers everything else combined, so it survives as the final candidate.

## Brute Force

> [!note]- Pseudo Code
> ```
> for i from 0 to n-1:
>     count = number of j with nums[j] == nums[i]
>     if count > n / 2: return nums[i]
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int majorityElement(vector<int>& nums) {
>         int n = nums.size();
>         for (int i = 0; i < n; i++) {
>             int count = 0;
>             for (int j = 0; j < n; j++) if (nums[j] == nums[i]) count++;  // count every value
>             if (count > n / 2) return nums[i];
>         }
>         return -1;  // unreachable: a majority element is guaranteed
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> candidate = none, votes = 0
> for x in nums:
>     if votes == 0: candidate = x
>     votes += (x == candidate) ? 1 : -1
> return candidate
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int majorityElement(vector<int>& nums) {
>         int candidate = 0, votes = 0;
>         for (int x : nums) {
>             if (votes == 0) candidate = x;          // start a new candidate
>             votes += (x == candidate) ? 1 : -1;     // others cancel one vote
>         }
>         return candidate;
>     }
> };
> ```

---
[[082-accounts-merge|← Prev]] · [[00-index|All Problems]] · [[084-subset-sum-equals-to-target|Next →]]
