---
number: 272
title: "Number of Divisible Triplet Sums"
difficulty: Core
topics: [Hashing, Arrays]
tags: [dsa, hashing, arrays]
status: todo
---
# Number of Divisible Triplet Sums

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Arrays</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `d`, return the number of triplets `(i, j, k)` with `i < j < k` such that `(nums[i] + nums[j] + nums[k])` is **divisible by `d`**.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 3, 4, 7, 8]`, `d = 5`
> **Output:** `3`
> **Explanation:** Triplets (0,1,2) → 10, (0,2,4) → 15 and (1,2,4) → 15 are divisible by 5.

> [!example] Example 2
> **Input:** `nums = [3, 3, 3, 3]`, `d = 3`
> **Output:** `4`
> **Explanation:** Every triplet sums to 9.

> [!example] Example 3
> **Input:** `nums = [3, 3, 3, 3]`, `d = 6`
> **Output:** `0`
> **Explanation:** Every triplet sums to 9, which isn't divisible by 6.

## Constraints

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 10^9`
- `1 <= d <= 10^9`

## Hints

> [!tip]- Hint 1
> Checking all triplets is O(n³). Fix the **last two** indices `j < k`; you then need to know how many earlier `i` have the right remainder.

> [!tip]- Hint 2
> Keep a hash map of remainders `nums[i] % d` for `i < j`. For each pair `(j, k)` with `k > j`, add `count[(d - (nums[j] + nums[k]) % d) % d]`, then add `nums[j] % d` to the map before moving `j` on.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     for j from i+1 to n-1:
>         for k from j+1 to n-1:
>             if (nums[i] + nums[j] + nums[k]) % d == 0: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int divisibleTripletCount(vector<int>& nums, int d) {
>         int n = nums.size(), count = 0;
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++)
>                 for (int k = j + 1; k < n; k++)
>                     count += ((long long)nums[i] + nums[j] + nums[k]) % d == 0;
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> seen = empty hash map (remainder -> count), count = 0
> for j from 0 to n-1:
>     for k from j+1 to n-1:
>         need = (d - (nums[j] + nums[k]) % d) % d
>         count += seen[need]
>     seen[nums[j] % d] += 1         // j becomes a possible i for later pairs
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int divisibleTripletCount(vector<int>& nums, int d) {
>         unordered_map<long long, int> seen;
>         int n = nums.size(), count = 0;
>         for (int j = 0; j < n; j++) {
>             for (int k = j + 1; k < n; k++) {
>                 long long need = (d - ((long long)nums[j] + nums[k]) % d) % d;
>                 auto it = seen.find(need);                  // earlier i with the right remainder
>                 if (it != seen.end()) count += it->second;
>             }
>             seen[nums[j] % d]++;
>         }
>         return count;
>     }
> };
> ```

---
[[271-shortest-superstring-ii|← Prev]] · [[00-index|All Problems]] · [[273-number-of-ways-to-build-sturdy-brick-wall|Next →]]
