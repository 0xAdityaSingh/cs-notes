---
number: 174
title: "Fractional Knapsack"
difficulty: Core
topics: [Greedy Algorithms, Sorting]
tags: [dsa, greedy-algorithms, sorting]
status: todo
---
# Fractional Knapsack

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> There are `n` items, item `i` has value `val[i]` and weight `wt[i]`. A knapsack holds at most `capacity` weight. You may take **any fraction** of an item (taking a fraction `f` of item `i` gives `f · val[i]` value and uses `f · wt[i]` weight).
>
> Return the **maximum total value** you can carry.

## Examples

> [!example] Example 1
> **Input:** `val = [60, 100, 120]`, `wt = [10, 20, 30]`, `capacity = 50`
> **Output:** `240.0`
> **Explanation:** Take items 1 and 2 fully (160), then 20/30 of item 3 (80).

> [!example] Example 2
> **Input:** `val = [500]`, `wt = [30]`, `capacity = 10`
> **Output:** `166.667`
> **Explanation:** Take a third of the only item.

> [!example] Example 3
> **Input:** `val = [10, 20]`, `wt = [5, 5]`, `capacity = 100`
> **Output:** `30.0`
> **Explanation:** Everything fits.

## Constraints

- `1 <= n <= 10^5`
- `1 <= val[i], wt[i] <= 10^4`
- `1 <= capacity <= 10^9`

## Hints

> [!tip]- Hint 1
> Because fractions are allowed, every unit of weight should go to whichever item gives the most value **per unit weight**.

> [!tip]- Hint 2
> Sort items by `val / wt` descending and fill greedily; only the last item taken can be partial.

## Brute Force

> [!note]- Pseudo Code
> ```
> used = all false, remaining = capacity, total = 0
> while remaining > 0:
>     best = unused item with the highest val/wt (linear scan)
>     if none: break
>     take = min(wt[best], remaining)
>     total += val[best] * take / wt[best]
>     remaining -= take, used[best] = true
> return total
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     double fractionalKnapsack(vector<int>& val, vector<int>& wt, int capacity) {
>         int n = val.size();
>         vector<bool> used(n, false);
>         double total = 0, remaining = capacity;
>         while (remaining > 0) {
>             int best = -1;
>             for (int i = 0; i < n; i++)  // rescan for the best remaining ratio every time
>                 if (!used[i] && (best == -1 || (double)val[i] / wt[i] > (double)val[best] / wt[best])) best = i;
>             if (best == -1) break;
>             double take = min((double)wt[best], remaining);
>             total += val[best] * take / wt[best];
>             remaining -= take;
>             used[best] = true;
>         }
>         return total;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort item indices by val/wt descending
> total = 0, remaining = capacity
> for each item in that order:
>     if wt <= remaining: total += val; remaining -= wt
>     else: total += val * remaining / wt; break
> return total
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     double fractionalKnapsack(vector<int>& val, vector<int>& wt, int capacity) {
>         int n = val.size();
>         vector<int> idx(n);
>         iota(idx.begin(), idx.end(), 0);
>         sort(idx.begin(), idx.end(), [&](int a, int b) {
>             return (long long)val[a] * wt[b] > (long long)val[b] * wt[a];  // ratio compare without division
>         });
>         double total = 0, remaining = capacity;
>         for (int i : idx) {
>             if (wt[i] <= remaining) { total += val[i]; remaining -= wt[i]; }
>             else { total += (double)val[i] * remaining / wt[i]; break; }
>         }
>         return total;
>     }
> };
> ```

---
[[173-construct-a-bst-from-a-preorder-traversal|← Prev]] · [[00-index|All Problems]] · [[175-maximum-sum-combination|Next →]]
