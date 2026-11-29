---
number: 60
title: "Maximum Profit in Job Scheduling"
difficulty: Pro
topics: [Dynamic Programming, Binary Search]
tags: [dsa, dynamic-programming, binary-search]
status: todo
---
# Maximum Profit in Job Scheduling

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Binary Search</span>

> [!abstract] Problem
> There are `n` jobs. Job `i` runs from `startTime[i]` to `endTime[i]` and earns `profit[i]`.
>
> Choose a set of jobs with **no overlapping time ranges** to maximise total profit. A job ending at time `X` doesn't overlap a job starting at `X`.

## Examples

> [!example] Example 1
> **Input:** `startTime = [1, 2, 3, 3]`, `endTime = [3, 4, 5, 6]`, `profit = [50, 10, 40, 70]`
> **Output:** `120`
> **Explanation:** Take jobs 1 (1–3, 50) and 4 (3–6, 70).

> [!example] Example 2
> **Input:** `startTime = [1, 2, 3, 4, 6]`, `endTime = [3, 5, 10, 6, 9]`, `profit = [20, 20, 100, 70, 60]`
> **Output:** `150`
> **Explanation:** Take 1–3 (20), 4–6 (70) and 6–9 (60).

> [!example] Example 3
> **Input:** `startTime = [1, 1, 1]`, `endTime = [2, 3, 4]`, `profit = [5, 6, 4]`
> **Output:** `6`
> **Explanation:** All jobs overlap, so only one can be taken.

## Constraints

- `1 <= n <= 5 * 10^4`
- `1 <= startTime[i] < endTime[i] <= 10^9`
- `1 <= profit[i] <= 10^4`

## Hints

> [!tip]- Hint 1
> Sort jobs by start time. For each job you either **skip** it or **take** it and jump to the first job that starts at or after its end.

> [!tip]- Hint 2
> Let `dp[i]` be the best profit from jobs `i..n-1`. Then `dp[i] = max(dp[i+1], profit[i] + dp[next(i)])`, and `next(i)` can be found by **binary search** on the sorted start times.

## Brute Force

> [!note]- Pseudo Code
> ```
> sort jobs by start
> best(i):
>     if i == n: return 0
>     j = first job after i with start >= end[i]   (linear scan)
>     return max(best(i + 1), profit[i] + best(j))
> return best(0)
> ```

> [!info] Complexity
> **Time:** `O(2^n) in the worst case` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     vector<array<int, 3>> jobs;  // {start, end, profit}
>     int best(int i) {
>         if (i == (int)jobs.size()) return 0;
>         int j = i + 1;
>         while (j < (int)jobs.size() && jobs[j][0] < jobs[i][1]) j++;  // linear search for next compatible
>         return max(best(i + 1), jobs[i][2] + best(j));                 // no memo: subproblems repeat
>     }
> public:
>     int jobScheduling(vector<int>& startTime, vector<int>& endTime, vector<int>& profit) {
>         jobs.clear();
>         for (size_t i = 0; i < startTime.size(); i++) jobs.push_back({startTime[i], endTime[i], profit[i]});
>         sort(jobs.begin(), jobs.end());
>         return best(0);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort jobs by start
> dp = array of n+1 zeros
> for i from n-1 down to 0:
>     j = lower_bound(starts, end[i])      // first job starting at or after this job ends
>     dp[i] = max(dp[i + 1], profit[i] + dp[j])
> return dp[0]
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int jobScheduling(vector<int>& startTime, vector<int>& endTime, vector<int>& profit) {
>         int n = startTime.size();
>         vector<array<int, 3>> jobs;
>         for (int i = 0; i < n; i++) jobs.push_back({startTime[i], endTime[i], profit[i]});
>         sort(jobs.begin(), jobs.end());
>         vector<int> starts(n), dp(n + 1, 0);
>         for (int i = 0; i < n; i++) starts[i] = jobs[i][0];
>         for (int i = n - 1; i >= 0; i--) {
>             int j = lower_bound(starts.begin(), starts.end(), jobs[i][1]) - starts.begin();
>             dp[i] = max(dp[i + 1], jobs[i][2] + dp[j]);  // skip it, or take it and jump past its end
>         }
>         return dp[0];
>     }
> };
> ```

---
[[059-find-the-duplicate-number|← Prev]] · [[00-index|All Problems]] · [[061-word-search|Next →]]
