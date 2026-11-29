---
number: 209
title: "Jump Game II"
difficulty: Pro
topics: [Greedy Algorithms]
tags: [dsa, greedy-algorithms]
status: todo
---
# Jump Game II

<span class="badge pro">Pro</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> You're given an array `nums` where `nums[i]` is the **maximum jump length** from index `i`. Starting at index `0`, return the **minimum number of jumps** to reach the last index. The last index is always reachable.

## Examples

> [!example] Example 1
> **Input:** `nums = [2, 3, 1, 1, 4]`
> **Output:** `2`
> **Explanation:** Jump to index 1, then 3 steps to the end.

> [!example] Example 2
> **Input:** `nums = [2, 3, 0, 1, 4]`
> **Output:** `2`

> [!example] Example 3
> **Input:** `nums = [0]`
> **Output:** `0`
> **Explanation:** Already at the last index.

## Constraints

- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 1000`
- The last index is reachable.

## Hints

> [!tip]- Hint 1
> Let `jumps[i]` be the fewest jumps to reach `i`. From every reachable `i`, relax all positions `i + 1 … i + nums[i]`. That's O(n²) in the worst case.

> [!tip]- Hint 2
> Think of it as BFS by levels: all indices reachable with `k` jumps form a contiguous window. Track the current window's end and the **farthest** index reachable from inside it; when you pass the end, you must take another jump.

## Brute Force

> [!note]- Pseudo Code
> ```
> jumps = array of infinity, jumps[0] = 0
> for i from 0 to n-1:
>     for j from 1 to nums[i]:
>         if i + j < n: jumps[i + j] = min(jumps[i + j], jumps[i] + 1)
> return jumps[n - 1]
> ```

> [!info] Complexity
> **Time:** `O(n · max jump)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int jump(vector<int>& nums) {
>         int n = nums.size();
>         vector<int> jumps(n, INT_MAX);
>         jumps[0] = 0;
>         for (int i = 0; i < n; i++) {
>             if (jumps[i] == INT_MAX) continue;
>             for (int j = 1; j <= nums[i] && i + j < n; j++)  // relax every landing spot
>                 jumps[i + j] = min(jumps[i + j], jumps[i] + 1);
>         }
>         return jumps[n - 1];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> jumps = 0, end = 0, farthest = 0
> for i from 0 to n-2:
>     farthest = max(farthest, i + nums[i])
>     if i == end:              // window of the current jump count is used up
>         jumps += 1
>         end = farthest
> return jumps
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int jump(vector<int>& nums) {
>         int jumps = 0, end = 0, farthest = 0;
>         for (int i = 0; i + 1 < (int)nums.size(); i++) {
>             farthest = max(farthest, i + nums[i]);
>             if (i == end) {  // must jump to go further
>                 jumps++;
>                 end = farthest;
>             }
>         }
>         return jumps;
>     }
> };
> ```

---
[[208-palindrome-partitioning-ii|← Prev]] · [[00-index|All Problems]] · [[210-best-time-to-buy-and-sell-stock-with-cooldown|Next →]]
