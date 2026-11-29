---
number: 165
title: "Minimize Max Distance to Gas Station"
difficulty: Pro
topics: [Binary Search]
tags: [dsa, binary-search]
status: todo
---
# Minimize Max Distance to Gas Station

<span class="badge pro">Pro</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> Gas stations sit at sorted positions `arr` on a road. You may add **`k` new stations** anywhere (not necessarily at integer positions).
>
> Minimise the **maximum distance between adjacent stations** after adding them, and return that distance. Answers within `10^-4` of the true value are accepted.

## Examples

> [!example] Example 1
> **Input:** `arr = [1, 2, 3, 4, 5]`, `k = 4`
> **Output:** `0.5`
> **Explanation:** One new station in the middle of each gap.

> [!example] Example 2
> **Input:** `arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, `k = 1`
> **Output:** `1.0`
> **Explanation:** Splitting one gap can't lower the others.

> [!example] Example 3
> **Input:** `arr = [1, 13, 17, 23]`, `k = 5`
> **Output:** `3.0`
> **Explanation:** Gaps 12, 4, 6 get 3, 1, 1 new stations → pieces 3, 2, 3.

## Constraints

- `2 <= arr.length <= 10^5`
- `0 <= arr[i] <= 10^9`, sorted and distinct
- `1 <= k <= 10^6`

## Hints

> [!tip]- Hint 1
> Placing stations one at a time into the gap whose current piece length is largest works, but costs O(k·n) (or O(k log n) with a heap).

> [!tip]- Hint 2
> Binary search on the answer `d`: a gap of length `g` needs `ceil(g / d) - 1` new stations. If the total is `<= k`, `d` is achievable, so try smaller.

## Brute Force

> [!note]- Pseudo Code
> ```
> added[i] = 0 for every gap i
> repeat k times:
>     pick the gap i with the largest gap[i] / (added[i] + 1)
>     added[i] += 1
> return max over gaps of gap[i] / (added[i] + 1)
> ```

> [!info] Complexity
> **Time:** `O(k·n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     double minimiseMaxDistance(vector<int>& arr, int k) {
>         int n = arr.size();
>         vector<int> added(n - 1, 0);
>         for (int s = 0; s < k; s++) {  // give each new station to the worst gap
>             int best = 0;
>             double bestLen = -1;
>             for (int i = 0; i < n - 1; i++) {
>                 double len = double(arr[i + 1] - arr[i]) / (added[i] + 1);
>                 if (len > bestLen) { bestLen = len; best = i; }
>             }
>             added[best]++;
>         }
>         double ans = 0;
>         for (int i = 0; i < n - 1; i++) ans = max(ans, double(arr[i + 1] - arr[i]) / (added[i] + 1));
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = 0, hi = largest gap
> while hi - lo > 1e-6:
>     mid = (lo + hi) / 2
>     needed = sum over gaps g of ceil(g / mid) - 1
>     if needed <= k: hi = mid else lo = mid
> return hi
> ```

> [!info] Complexity
> **Time:** `O(n log(maxGap / 1e-6))` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     long long needed(const vector<int>& arr, double d) {
>         long long cnt = 0;
>         for (int i = 0; i + 1 < (int)arr.size(); i++)
>             cnt += (long long)ceil((arr[i + 1] - arr[i]) / d) - 1;  // stations to cut this gap to <= d
>         return cnt;
>     }
> public:
>     double minimiseMaxDistance(vector<int>& arr, int k) {
>         double lo = 0, hi = 0;
>         for (int i = 0; i + 1 < (int)arr.size(); i++) hi = max(hi, double(arr[i + 1] - arr[i]));
>         while (hi - lo > 1e-6) {
>             double mid = (lo + hi) / 2;
>             if (needed(arr, mid) <= k) hi = mid;  // feasible: try smaller
>             else lo = mid;
>         }
>         return hi;
>     }
> };
> ```

---
[[164-balanced-paranthesis|← Prev]] · [[00-index|All Problems]] · [[166-power-set|Next →]]
