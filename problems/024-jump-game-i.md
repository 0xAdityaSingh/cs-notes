---
number: 24
title: "Jump Game - I"
difficulty: Core
topics: [Greedy Algorithms]
tags: [dsa, greedy-algorithms]
status: todo
---
# Jump Game - I

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> You're given an array `nums` where `nums[i]` is the **maximum jump length** from index `i`. Starting at index `0`, return `true` if you can reach the last index.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 3, 1, 1, 4]`
> **Output:** `true`
> **Explanation:** Jump 1 step to index 1, then 3 steps to the end.

> [!example] Example 2
> **Input:** `nums = [3, 2, 1, 0, 4]`
> **Output:** `false`
> **Explanation:** Every path lands on index 3, whose jump length is 0.

> [!example] Example 3
> **Input:** `nums = [0]`
> **Output:** `true`
> **Explanation:** Already at the last index.

## Constraints

- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 10^5`

## Hints

> [!tip]- Hint 1
> You could track which indices are reachable by trying every jump from every reachable index, but that's O(n²).

> [!tip]- Hint 2
> Keep the **farthest index reachable** so far. Walk left to right; if you ever stand on an index beyond it, you're stuck.

## Brute Force

> [!note]- Pseudo Code
> ```
> reachable = array of false, reachable[0] = true
> for i from 0 to n-1:
>     if not reachable[i]: continue
>     for j from 1 to nums[i]:
>         if i + j < n: reachable[i + j] = true
> return reachable[n - 1]
> ```

> [!info] Complexity
> **Time:** `O(n · max jump)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canJump(vector<int>& nums) {
>         int n = nums.size();
>         vector<bool> reachable(n, false);
>         reachable[0] = true;
>         for (int i = 0; i < n; i++) {
>             if (!reachable[i]) continue;
>             for (int j = 1; j <= nums[i] && i + j < n; j++)
>                 reachable[i + j] = true;  // mark every landing spot
>         }
>         return reachable[n - 1];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> farthest = 0
> for i from 0 to n-1:
>     if i > farthest: return false
>     farthest = max(farthest, i + nums[i])
> return true
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canJump(vector<int>& nums) {
>         int farthest = 0;
>         for (int i = 0; i < (int)nums.size(); i++) {
>             if (i > farthest) return false;  // can't even stand here
>             farthest = max(farthest, i + nums[i]);
>         }
>         return true;
>     }
> };
> ```

---
[[023-implement-min-stack|← Prev]] · [[00-index|All Problems]] · [[025-longest-common-subsequence|Next →]]
