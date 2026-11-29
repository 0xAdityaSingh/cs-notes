---
number: 163
title: "Count Subarrays with Given XOR K"
difficulty: Pro
topics: [Hashing, Bit Manipulation]
tags: [dsa, hashing, bit-manipulation]
status: todo
---
# Count Subarrays with Given XOR K

<span class="badge pro">Pro</span> <span class="badge topic">Hashing</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `k`, return the number of **subarrays** whose elements XOR to exactly `k`.

## Examples

> [!example] Example 1
> **Input:** `nums = [4, 2, 2, 6, 4]`, `k = 6`
> **Output:** `4`
> **Explanation:** `[4,2]`, `[4,2,2,6,4]`, `[2,2,6]`, `[6]`.

> [!example] Example 2
> **Input:** `nums = [5, 6, 7, 8, 9]`, `k = 5`
> **Output:** `2`
> **Explanation:** `[5]` and `[5,6,7,8,9]`.

> [!example] Example 3
> **Input:** `nums = [0, 0]`, `k = 0`
> **Output:** `3`
> **Explanation:** `[0]`, `[0]` and `[0,0]`.

## Constraints

- `1 <= nums.length <= 10^5`
- `0 <= nums[i], k <= 10^9`

## Hints

> [!tip]- Hint 1
> XOR of `nums[i..j]` is `prefix[j+1] ^ prefix[i]`. Checking every pair is O(n²).

> [!tip]- Hint 2
> `prefix[i] ^ prefix[j+1] == k` means `prefix[i] == prefix[j+1] ^ k`. Count earlier prefix XORs in a hash map as you scan, starting with `{0: 1}`.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     x = 0
>     for j from i to n-1:
>         x ^= nums[j]
>         if x == k: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     long long subarraysWithXorK(vector<int>& nums, int k) {
>         long long count = 0;
>         int n = nums.size();
>         for (int i = 0; i < n; i++) {
>             int x = 0;
>             for (int j = i; j < n; j++) {  // every subarray starting at i
>                 x ^= nums[j];
>                 if (x == k) count++;
>             }
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> seen = {0: 1}, x = 0, count = 0
> for v in nums:
>     x ^= v
>     count += seen[x ^ k]
>     seen[x] += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     long long subarraysWithXorK(vector<int>& nums, int k) {
>         unordered_map<int, int> seen{{0, 1}};  // prefix XOR -> how many times seen
>         int x = 0;
>         long long count = 0;
>         for (int v : nums) {
>             x ^= v;
>             auto it = seen.find(x ^ k);  // earlier prefix that cancels to k
>             if (it != seen.end()) count += it->second;
>             seen[x]++;
>         }
>         return count;
>     }
> };
> ```

---
[[162-best-time-to-buy-and-sell-stock-iv|← Prev]] · [[00-index|All Problems]] · [[164-balanced-paranthesis|Next →]]
