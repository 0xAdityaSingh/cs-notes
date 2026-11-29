---
number: 73
title: "Burst Balloons"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Burst Balloons

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> You have `n` balloons, each painted with a number `nums[i]`. Bursting balloon `i` earns `nums[left] * nums[i] * nums[right]` coins, where `left` and `right` are its **current** neighbours (treat out-of-range neighbours as `1`). After bursting, the neighbours become adjacent. Return the **maximum coins** you can collect by bursting all balloons.

## Examples

> [!example] Example 1
> **Input:** `nums = [3,1,5,8]`
> **Output:** `167`
> **Explanation:** Burst 1, 5, 3, 8: 3·1·5 + 3·5·8 + 1·3·8 + 1·8·1 = 15 + 120 + 24 + 8 = 167.

> [!example] Example 2
> **Input:** `nums = [1,5]`
> **Output:** `10`
> **Explanation:** Burst 1 (1·1·5 = 5), then 5 (1·5·1 = 5).

> [!example] Example 3
> **Input:** `nums = [7]`
> **Output:** `7`
> **Explanation:** A single balloon: 1·7·1.

## Constraints

- `1 <= n <= 300`
- `0 <= nums[i] <= 100`

## Hints

> [!tip]- Hint 1
> Choosing the **first** balloon to burst is hard, because its neighbours keep changing. Instead pick which balloon in a range is burst **last**: its neighbours are then the range's fixed boundaries.

> [!tip]- Hint 2
> Pad `nums` with `1` on both ends. Let `dp[l][r]` be the best coins from bursting everything strictly between `l` and `r`. Then `dp[l][r] = max over k in (l, r) of dp[l][k] + val[l]·val[k]·val[r] + dp[k][r]`, filled by increasing interval length.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(list):
>     if list is empty: return 0
>     result = 0
>     for each position i in list:
>         gain = left(i) * list[i] * right(i)       // 1 if no neighbour
>         result = max(result, gain + best(list without i))
>     return result
> ```

> [!info] Complexity
> **Time:** `O(n!)` · **Space:** `O(n²) for the copies on the stack`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(vector<int>& a) {
>         if (a.empty()) return 0;
>         int result = 0;
>         for (int i = 0; i < (int)a.size(); i++) {
>             int left = i > 0 ? a[i - 1] : 1, right = i + 1 < (int)a.size() ? a[i + 1] : 1;
>             vector<int> rest(a);
>             rest.erase(rest.begin() + i);   // try bursting i first
>             result = max(result, left * a[i] * right + best(rest));
>         }
>         return result;
>     }
> public:
>     int maxCoins(vector<int>& nums) { return best(nums); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> val = [1] + nums + [1], m = val.length
> dp = m x m zeros
> for len from 2 to m-1:                 // distance between the fixed ends
>     for l from 0 to m-1-len:
>         r = l + len
>         for k from l+1 to r-1:         // k is the last balloon burst in (l, r)
>             dp[l][r] = max(dp[l][r], dp[l][k] + val[l]*val[k]*val[r] + dp[k][r])
> return dp[0][m-1]
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(n²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxCoins(vector<int>& nums) {
>         vector<int> val = {1};
>         val.insert(val.end(), nums.begin(), nums.end());
>         val.push_back(1);
>         int m = val.size();
>         vector<vector<int>> dp(m, vector<int>(m, 0));
>         for (int len = 2; len < m; len++)
>             for (int l = 0; l + len < m; l++) {
>                 int r = l + len;
>                 for (int k = l + 1; k < r; k++)  // k bursts last, so l and r are its neighbours
>                     dp[l][r] = max(dp[l][r], dp[l][k] + val[l] * val[k] * val[r] + dp[k][r]);
>             }
>         return dp[0][m - 1];
>     }
> };
> ```

---
[[072-meeting-rooms|← Prev]] · [[00-index|All Problems]] · [[074-meeting-rooms-ii|Next →]]
