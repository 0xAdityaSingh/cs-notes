---
number: 160
title: "Job Sequencing Problem"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Job Sequencing Problem

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> You're given `n` jobs, each as `[id, deadline, profit]`. Every job takes **one unit of time**, only one job can run at a time, and a job earns its profit only if it finishes **on or before its deadline**.
>
> Return `[number of jobs done, maximum total profit]`.

## Examples

> [!example] Example 1
> **Input:** `jobs = [[1,4,20], [2,1,10], [3,1,40], [4,1,30]]`
> **Output:** `[2, 60]`
> **Explanation:** Do job 3 (deadline 1, profit 40) then job 1 (profit 20).

> [!example] Example 2
> **Input:** `jobs = [[1,2,100], [2,1,19], [3,2,27], [4,1,25], [5,1,15]]`
> **Output:** `[2, 127]`
> **Explanation:** Jobs 1 and 3 fill slots 1 and 2.

> [!example] Example 3
> **Input:** `jobs = [[1,1,5]]`
> **Output:** `[1, 5]`
> **Explanation:** A single job.

## Constraints

- `1 <= n <= 10^5`
- `1 <= deadline <= n`
- `1 <= profit <= 500`

## Hints

> [!tip]- Hint 1
> Trying every subset of jobs and checking whether it can be scheduled is exponential. Which job should get first claim on a time slot?

> [!tip]- Hint 2
> Take jobs in **decreasing profit**. Put each one in the **latest free slot** at or before its deadline; skip it if none is free. A disjoint-set over slots finds that slot fast.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = (0, 0)
> for every subset of jobs:
>     sort the subset by deadline
>     feasible if the k-th job (1-based) has deadline >= k for all k
>     if feasible: best = max by profit (then count)
> return best
> ```

> [!info] Complexity
> **Time:** `O(2^n · n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> jobScheduling(vector<vector<int>>& jobs) {
>         int n = jobs.size();
>         int bestCount = 0, bestProfit = 0;
>         for (int mask = 1; mask < (1 << n); mask++) {  // every subset
>             vector<int> deadlines;
>             int profit = 0;
>             for (int i = 0; i < n; i++)
>                 if (mask >> i & 1) { deadlines.push_back(jobs[i][1]); profit += jobs[i][2]; }
>             sort(deadlines.begin(), deadlines.end());
>             bool ok = true;
>             for (int k = 0; k < (int)deadlines.size(); k++)
>                 if (deadlines[k] < k + 1) { ok = false; break; }
>             if (ok && profit > bestProfit) { bestProfit = profit; bestCount = deadlines.size(); }
>         }
>         return {bestCount, bestProfit};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort jobs by profit, descending
> parent[t] = t for t in 0..maxDeadline     // find(t) = latest free slot <= t (0 = none)
> for each job:
>     slot = find(job.deadline)
>     if slot > 0:
>         count += 1, profit += job.profit
>         parent[slot] = slot - 1           // slot used; next search falls through
> return [count, profit]
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<int> parent;
>     int find(int t) { return parent[t] == t ? t : parent[t] = find(parent[t]); }
> public:
>     vector<int> jobScheduling(vector<vector<int>>& jobs) {
>         sort(jobs.begin(), jobs.end(), [](const vector<int>& a, const vector<int>& b) { return a[2] > b[2]; });
>         int maxD = 0;
>         for (auto& j : jobs) maxD = max(maxD, j[1]);
>         parent.resize(maxD + 1);
>         iota(parent.begin(), parent.end(), 0);
>         int count = 0, profit = 0;
>         for (auto& j : jobs) {
>             int slot = find(j[1]);  // latest free slot at or before the deadline
>             if (slot > 0) {
>                 count++; profit += j[2];
>                 parent[slot] = slot - 1;
>             }
>         }
>         return {count, profit};
>     }
> };
> ```

---
[[159-best-time-to-buy-and-sell-stock-iii|← Prev]] · [[00-index|All Problems]] · [[161-pascals-triangle-i|Next →]]
