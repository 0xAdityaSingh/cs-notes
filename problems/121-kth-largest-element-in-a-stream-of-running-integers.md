---
number: 121
title: "Kth Largest Element in a Stream"
difficulty: Pro
topics: [Heaps, Design]
tags: [dsa, heaps, design]
status: todo
---
# Kth Largest Element in a Stream

<span class="badge pro">Pro</span> <span class="badge topic">Heaps</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a class that finds the **k-th largest** element in a stream of numbers (k-th in sorted order, duplicates counted).
> - `KthLargest(k, nums)`: start with the initial numbers.
> - `add(val)`: append `val` to the stream and return the current k-th largest.
>
> At least `k` numbers exist whenever `add` returns.

## Examples

> [!example] Example 1
> **Input:** `k = 3`, `nums = [4, 5, 8, 2]`, then `add(3)`, `add(5)`, `add(10)`, `add(9)`, `add(4)`
> **Output:** `4, 5, 5, 8, 8`

> [!example] Example 2
> **Input:** `k = 1`, `nums = []`, then `add(-3)`, `add(-2)`, `add(-4)`, `add(0)`, `add(4)`
> **Output:** `-3, -2, -2, 0, 4`
> **Explanation:** With `k = 1` it's a running maximum.

> [!example] Example 3
> **Input:** `k = 2`, `nums = [0]`, then `add(-1)`, `add(1)`, `add(-2)`, `add(-4)`, `add(3)`
> **Output:** `-1, 0, 0, 0, 1`

## Constraints

- `1 <= k <= 10^4`
- `0 <= nums.length <= 10^4`
- At most `10^4` calls to `add`.

## Hints

> [!tip]- Hint 1
> Keeping the whole stream sorted makes each `add` O(n). You only ever care about the top `k` values.

> [!tip]- Hint 2
> Keep a **min-heap of size k**. Its top is the k-th largest. On `add`, push and pop if the size exceeds `k`.

## Brute Force

> [!note]- Pseudo Code
> ```
> sorted = all numbers in descending order
> add(val):
>     insert val at its sorted position
>     return sorted[k - 1]
> ```

> [!info] Complexity
> **Time:** `O(n) per add` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class KthLargest {
>     int k;
>     vector<int> desc;  // whole stream, largest first
> public:
>     KthLargest(int k, vector<int>& nums) : k(k), desc(nums) { sort(desc.rbegin(), desc.rend()); }
>     int add(int val) {
>         desc.insert(upper_bound(desc.begin(), desc.end(), val, greater<int>()), val);  // O(n) shift
>         return desc[k - 1];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> heap = min-heap
> constructor: push every num, popping while size > k
> add(val):
>     push val
>     if size > k: pop
>     return heap.top
> ```

> [!info] Complexity
> **Time:** `O(log k) per add` · **Space:** `O(k)`

> [!success]- C++ Code
> ```cpp
> class KthLargest {
>     int k;
>     priority_queue<int, vector<int>, greater<int>> heap;  // the k largest so far
> public:
>     KthLargest(int k, vector<int>& nums) : k(k) {
>         for (int x : nums) add(x);
>     }
>     int add(int val) {
>         heap.push(val);
>         if ((int)heap.size() > k) heap.pop();
>         return heap.top();
>     }
> };
> ```

---
[[120-merge-overlapping-subintervals|← Prev]] · [[00-index|All Problems]] · [[122-two-sum-in-bst|Next →]]
