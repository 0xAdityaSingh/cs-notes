---
number: 346
title: "Single Number - III"
difficulty: Pro
topics: [Bit Manipulation]
tags: [dsa, bit-manipulation]
status: todo
---
# Single Number - III

<span class="badge pro">Pro</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> In the integer array `nums`, **exactly two** elements appear once and every other element appears **exactly twice**. Return the two single elements, in any order.
>
> Aim for linear time and constant extra space.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 1, 3, 2, 5]`
> **Output:** `[3, 5]`
> **Explanation:** `[5, 3]` is also accepted.

> [!example] Example 2
> **Input:** `nums = [-1, 0]`
> **Output:** `[-1, 0]`
> **Explanation:** Both elements are singles.

> [!example] Example 3
> **Input:** `nums = [0, 1]`
> **Output:** `[1, 0]`
> **Explanation:** Any order is fine.

## Constraints

- `2 <= nums.length <= 3 * 10^4`
- `-2^31 <= nums[i] <= 2^31 - 1`
- Exactly two elements appear once; all others appear twice.

## Hints

> [!tip]- Hint 1
> XOR of the whole array cancels the pairs and leaves `a ^ b`, where `a` and `b` are the two singles. Since `a != b`, that value has at least one set bit.

> [!tip]- Hint 2
> Pick any set bit of `a ^ b` (the lowest: `x & -x`). It splits the array into two groups, with `a` and `b` in different groups and every pair inside one group. XOR each group separately.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = hash map value -> occurrences
> for x in nums: count[x] += 1
> return the keys with count 1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> singleNumber(vector<int>& nums) {
>         unordered_map<int, int> count;
>         for (int x : nums) count[x]++;
>         vector<int> res;
>         for (auto& [x, c] : count)
>             if (c == 1) res.push_back(x);
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> x = XOR of all nums                 // = a ^ b
> low = lowest set bit of x
> a = 0, b = 0
> for v in nums:
>     if v & low: a ^= v
>     else: b ^= v
> return [a, b]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> singleNumber(vector<int>& nums) {
>         unsigned x = 0;
>         for (int v : nums) x ^= (unsigned)v;
>         unsigned low = x & (~x + 1);  // lowest set bit; unsigned avoids overflow on INT_MIN
>         int a = 0, b = 0;
>         for (int v : nums) {
>             if ((unsigned)v & low) a ^= v;
>             else b ^= v;
>         }
>         return {a, b};
>     }
> };
> ```

---
[[345-one-edit-distance|← Prev]] · [[00-index|All Problems]] · [[347-number-of-distinct-islands|Next →]]
