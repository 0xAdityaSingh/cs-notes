---
number: 269
title: "Maximum Vacation Days"
difficulty: Pro
topics: [Dynamic Programming, Graphs]
tags: [dsa, dynamic-programming, graphs]
status: todo
---
# Maximum Vacation Days

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Graphs</span>

> [!abstract] Problem
> You can travel between `n` cities over `k` weeks, starting in city `0` on the Monday of week 0.
> - `flights[i][j] = 1` means there's a flight from city `i` to city `j` (you may also stay put). You can take at most one flight per week, only on Monday, and it takes no vacation time.
> - `days[i][w]` is the maximum number of vacation days you can take in city `i` during week `w`.
>
> Return the **maximum vacation days** you can take over the `k` weeks.

## Examples

> [!example] Example 1
> **Input:** `flights = [[0,1,1],[1,0,1],[1,1,0]]`, `days = [[1,3,1],[6,0,3],[3,3,3]]`
> **Output:** `12`
> **Explanation:** Week 0 fly to city 1 (6 days), week 1 fly to city 2 (3 days), week 2 stay in city 2 (3 days).

> [!example] Example 2
> **Input:** `flights = [[0,0,0],[0,0,0],[0,0,0]]`, `days = [[1,1,1],[7,7,7],[7,7,7]]`
> **Output:** `3`
> **Explanation:** No flights: stay in city 0 all three weeks.

> [!example] Example 3
> **Input:** `flights = [[0,1,1],[1,0,1],[1,1,0]]`, `days = [[7,0,0],[0,7,0],[0,0,7]]`
> **Output:** `21`
> **Explanation:** City 0 → city 1 → city 2, 7 days each week.

## Constraints

- `1 <= n, k <= 100`
- `flights[i][i] == 0`
- `0 <= days[i][w] <= 7`

## Hints

> [!tip]- Hint 1
> The only state that matters at the start of a week is **which city you're in**. Try every reachable city for every week.

> [!tip]- Hint 2
> Let `dp[c]` be the best total so far ending in city `c`. For each week, a city `c` is reachable from `p` if `p == c` or `flights[p][c] == 1`; then `newdp[c] = max(dp[p]) + days[c][w]`.

## Brute Force

> [!note]- Pseudo Code
> ```
> best(city, week):
>     if week == k: return 0
>     result = 0
>     for next from 0 to n-1:
>         if next == city or flights[city][next] == 1:
>             result = max(result, days[next][week] + best(next, week + 1))
>     return result
> return best(0, 0)
> ```

> [!info] Complexity
> **Time:** `O(n^k)` · **Space:** `O(k) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int best(int city, int week, vector<vector<int>>& f, vector<vector<int>>& d) {
>         if (week == (int)d[0].size()) return 0;
>         int result = 0;
>         for (int next = 0; next < (int)f.size(); next++)
>             if (next == city || f[city][next])  // stay or fly on Monday
>                 result = max(result, d[next][week] + best(next, week + 1, f, d));
>         return result;
>     }
> public:
>     int maxVacationDays(vector<vector<int>>& flights, vector<vector<int>>& days) {
>         return best(0, 0, flights, days);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of n: -infinity, dp[0] = 0          // where you can be before week 0
> for week from 0 to k-1:
>     next = array of n: -infinity
>     for c from 0 to n-1:
>         for p from 0 to n-1:
>             if dp[p] > -infinity and (p == c or flights[p][c]):
>                 next[c] = max(next[c], dp[p] + days[c][week])
>     dp = next
> return max(dp)
> ```

> [!info] Complexity
> **Time:** `O(k · n²)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxVacationDays(vector<vector<int>>& flights, vector<vector<int>>& days) {
>         int n = flights.size(), k = days[0].size();
>         vector<int> dp(n, INT_MIN);
>         dp[0] = 0;
>         for (int w = 0; w < k; w++) {
>             vector<int> nxt(n, INT_MIN);
>             for (int c = 0; c < n; c++)
>                 for (int p = 0; p < n; p++)
>                     if (dp[p] != INT_MIN && (p == c || flights[p][c]))  // can be in c this week
>                         nxt[c] = max(nxt[c], dp[p] + days[c][w]);
>             dp = nxt;
>         }
>         return *max_element(dp.begin(), dp.end());
>     }
> };
> ```

---
[[268-count-primes-in-range-l-to-r|← Prev]] · [[00-index|All Problems]] · [[270-basic-calculator-iii|Next →]]
