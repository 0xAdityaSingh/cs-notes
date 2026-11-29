---
number: 329
title: "Fruit Into Baskets"
difficulty: Core
topics: [Arrays, Sliding Window]
tags: [dsa, arrays, sliding-window]
status: todo
---
# Fruit Into Baskets

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sliding Window</span>

> [!abstract] Problem
> Trees stand in a row; `fruits[i]` is the type of fruit on tree `i`. You have **two baskets**, each holding one fruit type (any amount). Starting from any tree, you pick one fruit from every tree moving right, and stop when a tree's fruit fits neither basket.
>
> Return the **maximum number of fruits** you can pick, which is the length of the longest subarray with at most 2 distinct values.

## Examples

> [!example] Example 1
> **Input:** `fruits = [1, 2, 1]`
> **Output:** `3`

> [!example] Example 2
> **Input:** `fruits = [1, 2, 3, 2, 2]`
> **Output:** `4`
> **Explanation:** Pick `[2, 3, 2, 2]`.

> [!example] Example 3
> **Input:** `fruits = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]`
> **Output:** `5`
> **Explanation:** Pick `[1, 2, 1, 1, 2]`.

## Constraints

- `1 <= fruits.length <= 10^5`
- `0 <= fruits[i] < fruits.length`

## Hints

> [!tip]- Hint 1
> You want the longest window with at most two distinct types.

> [!tip]- Hint 2
> Use a **sliding window** with a count per type. When a third type enters, shrink from the left until only two types remain.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i in 0..n-1:
>     types = empty set
>     for j in i..n-1:
>         add fruits[j] to types
>         if |types| > 2: break
>         best = max(best, j - i + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1) (set holds at most 3)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int totalFruit(vector<int>& fruits) {
>         int n = fruits.size(), best = 0;
>         for (int i = 0; i < n; i++) {
>             set<int> types;
>             for (int j = i; j < n; j++) {
>                 types.insert(fruits[j]);
>                 if (types.size() > 2) break;  // third type: stop this start
>                 best = max(best, j - i + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = empty map, left = 0, best = 0
> for right in 0..n-1:
>     count[fruits[right]] += 1
>     while count has more than 2 keys:
>         count[fruits[left]] -= 1, drop the key if it hits 0
>         left += 1
>     best = max(best, right - left + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int totalFruit(vector<int>& fruits) {
>         unordered_map<int, int> count;
>         int left = 0, best = 0;
>         for (int right = 0; right < (int)fruits.size(); right++) {
>             count[fruits[right]]++;
>             while (count.size() > 2) {  // shrink until two types remain
>                 if (--count[fruits[left]] == 0) count.erase(fruits[left]);
>                 left++;
>             }
>             best = max(best, right - left + 1);
>         }
>         return best;
>     }
> };
> ```

---
[[328-lemonade-change|← Prev]] · [[00-index|All Problems]] · [[330-partition-a-set-into-two-subsets-with-minimum-absolute-sum-difference|Next →]]
