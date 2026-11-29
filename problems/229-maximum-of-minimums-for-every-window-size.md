---
number: 229
title: "Maximum of Minimums for Every Window Size"
difficulty: Core
topics: [Stack & Queues, Monotonic Stack]
tags: [dsa, stack-queues, monotonic-stack]
status: todo
---
# Maximum of Minimums for Every Window Size

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Monotonic Stack</span>

> [!abstract] Problem
> Given an array `arr` of size `n`, for every window size `w` from `1` to `n`, look at the **minimum** of every window of size `w` and take the **maximum** of those minimums.
>
> Return the `n` answers, for `w = 1, 2, …, n`.

## Examples

> [!example] Example 1
> **Input:** `arr = [10, 20, 30, 50, 10, 70, 30]`
> **Output:** `[70, 30, 20, 10, 10, 10, 10]`
> **Explanation:** For `w = 2`, the windows' minimums are `10, 20, 30, 10, 10, 30`, and the largest is 30.

> [!example] Example 2
> **Input:** `arr = [10, 20, 30]`
> **Output:** `[30, 20, 10]`

> [!example] Example 3
> **Input:** `arr = [5]`
> **Output:** `[5]`

## Constraints

- `1 <= n <= 10^5`
- `1 <= arr[i] <= 10^6`

## Hints

> [!tip]- Hint 1
> Directly computing every window's minimum for every size is O(n²) at best.

> [!tip]- Hint 2
> Flip it around: `arr[i]` is the minimum of windows up to length `len = next smaller index − previous smaller index − 1`. Record `ans[len] = max(ans[len], arr[i])`, then sweep from big sizes to small: `ans[w] = max(ans[w], ans[w + 1])`.

## Brute Force

> [!note]- Pseudo Code
> ```
> for w from 1 to n:
>     best = -infinity
>     for each start i from 0 to n - w:
>         best = max(best, min(arr[i .. i+w-1]))      // running min as the window grows
>     ans[w] = best
> ```

> [!info] Complexity
> **Time:** `O(n²) (window minimum kept incrementally per start)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maxOfMin(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> ans(n, INT_MIN);
>         for (int i = 0; i < n; i++) {
>             int mn = INT_MAX;
>             for (int j = i; j < n; j++) {        // window arr[i..j]
>                 mn = min(mn, arr[j]);
>                 ans[j - i] = max(ans[j - i], mn);
>             }
>         }
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> left[i]  = index of the previous smaller element (or -1)
> right[i] = index of the next smaller element (or n)     // both with a monotonic stack
> ans = array of n + 1 values, all -infinity
> for each i: len = right[i] - left[i] - 1; ans[len] = max(ans[len], arr[i])
> for w from n - 1 down to 1: ans[w] = max(ans[w], ans[w + 1])
> return ans[1 .. n]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maxOfMin(vector<int>& arr) {
>         int n = arr.size();
>         vector<int> left(n, -1), right(n, n);
>         stack<int> st;
>         for (int i = 0; i < n; i++) {
>             while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
>             if (!st.empty()) left[i] = st.top();
>             st.push(i);
>         }
>         st = stack<int>();
>         for (int i = n - 1; i >= 0; i--) {
>             while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
>             if (!st.empty()) right[i] = st.top();
>             st.push(i);
>         }
>         vector<int> ans(n + 1, INT_MIN);
>         for (int i = 0; i < n; i++) {
>             int len = right[i] - left[i] - 1;  // longest window where arr[i] is the minimum
>             ans[len] = max(ans[len], arr[i]);
>         }
>         for (int w = n - 1; w >= 1; w--) ans[w] = max(ans[w], ans[w + 1]);  // smaller windows do at least as well
>         return vector<int>(ans.begin() + 1, ans.end());
>     }
> };
> ```

---
[[228-hand-of-straights|← Prev]] · [[00-index|All Problems]] · [[230-bst-iterator|Next →]]
