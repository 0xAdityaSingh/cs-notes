---
number: 300
title: "Next Greater Element - 2"
difficulty: Core
topics: [Stack & Queues, Monotonic Stack]
tags: [dsa, stack-queues, monotonic-stack]
status: todo
---
# Next Greater Element - 2

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Monotonic Stack</span>

> [!abstract] Problem
> Given a **circular** integer array `nums` (the element after the last one is the first one), return an array where `ans[i]` is the **next greater element** of `nums[i]`: the first larger value found by walking forward (wrapping around). If none exists, use `-1`.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 2, 1]`
> **Output:** `[2, -1, 2]`
> **Explanation:** The last 1 wraps around to find 2.

> [!example] Example 2
> **Input:** `nums = [1, 2, 3, 4, 3]`
> **Output:** `[2, 3, 4, -1, 4]`
> **Explanation:** 4 is the maximum, so it has no greater element.

> [!example] Example 3
> **Input:** `nums = [5]`
> **Output:** `[-1]`
> **Explanation:** A single element has nothing greater.

## Constraints

- `1 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`

## Hints

> [!tip]- Hint 1
> For each index, walk forward up to `n − 1` steps (using `% n` to wrap) until you find something larger. That's O(n²).

> [!tip]- Hint 2
> Walk the array **twice** from right to left with a **monotonic stack** of candidates: pop everything not greater than the current value; the stack top (if any) is the answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> ans = array of n, all -1
> for i in 0..n-1:
>     for step in 1..n-1:
>         j = (i + step) % n
>         if nums[j] > nums[i]: ans[i] = nums[j]; break
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> nextGreaterElements(vector<int>& nums) {
>         int n = nums.size();
>         vector<int> ans(n, -1);
>         for (int i = 0; i < n; i++)
>             for (int step = 1; step < n; step++) {
>                 int j = (i + step) % n;  // wrap around
>                 if (nums[j] > nums[i]) { ans[i] = nums[j]; break; }
>             }
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> ans = array of n, all -1; stack = empty (values)
> for i from 2n-1 down to 0:
>     x = nums[i % n]
>     while stack not empty and stack.top <= x: stack.pop()
>     if i < n and stack not empty: ans[i] = stack.top
>     stack.push(x)
> return ans
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> nextGreaterElements(vector<int>& nums) {
>         int n = nums.size();
>         vector<int> ans(n, -1);
>         stack<int> st;  // decreasing from bottom to top
>         for (int i = 2 * n - 1; i >= 0; i--) {  // second lap supplies the wrap-around
>             int x = nums[i % n];
>             while (!st.empty() && st.top() <= x) st.pop();
>             if (i < n && !st.empty()) ans[i] = st.top();
>             st.push(x);
>         }
>         return ans;
>     }
> };
> ```

---
[[299-fibonacci-number|← Prev]] · [[00-index|All Problems]] · [[301-boundary-of-binary-tree|Next →]]
