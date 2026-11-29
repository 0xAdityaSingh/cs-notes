---
number: 281
title: "Remove K Digits"
difficulty: Core
topics: [Stack & Queues, Greedy Algorithms]
tags: [dsa, stack-queues, greedy-algorithms]
status: todo
---
# Remove K Digits

<span class="badge core">Core</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> Given a non-negative integer `num` as a string and an integer `k`, remove exactly `k` digits so the remaining number is as **small as possible**. Return it as a string without leading zeros (return `"0"` if nothing is left).

## Examples

> [!example] Example 1
> **Input:** `num = "1432219"`, `k = 3`
> **Output:** `"1219"`
> **Explanation:** Remove 4, 3 and 2.

> [!example] Example 2
> **Input:** `num = "10200"`, `k = 1`
> **Output:** `"200"`
> **Explanation:** Remove the leading 1; the leading zero is dropped.

> [!example] Example 3
> **Input:** `num = "10"`, `k = 2`
> **Output:** `"0"`
> **Explanation:** Every digit is removed.

## Constraints

- `1 <= k <= num.length <= 10^5`
- `num` has only digits and no leading zeros (except `"0"` itself).

## Hints

> [!tip]- Hint 1
> To make the number smallest, the leftmost digits matter most. Removing the first digit that is bigger than the digit after it is always a good single move.

> [!tip]- Hint 2
> Doing that k times rescans the string. Instead keep a **monotonic increasing stack**: while the top is bigger than the current digit and you still have removals left, pop it. Remove any leftover k from the end.

## Brute Force

> [!note]- Pseudo Code
> ```
> repeat k times:
>     i = first index with num[i] > num[i+1], or the last index if none
>     remove num[i]
> strip leading zeros; return "0" if empty
> ```

> [!info] Complexity
> **Time:** `O(n · k)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string removeKdigits(string num, int k) {
>         while (k-- > 0) {
>             size_t i = 0;
>             while (i + 1 < num.size() && num[i] <= num[i + 1]) i++;  // first "peak"
>             num.erase(i, 1);
>         }
>         size_t z = num.find_first_not_of('0');
>         return z == string::npos ? "0" : num.substr(z);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> st = empty string used as a stack
> for d in num:
>     while k > 0 and st not empty and st.back > d:
>         st.pop_back(); k -= 1
>     st.push_back(d)
> remove k more digits from the end
> strip leading zeros; return "0" if empty
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string removeKdigits(string num, int k) {
>         string st;
>         for (char d : num) {
>             while (k > 0 && !st.empty() && st.back() > d) { st.pop_back(); k--; }  // bigger digit to the left: drop it
>             st.push_back(d);
>         }
>         st.resize(st.size() - min<size_t>(k, st.size()));  // still need removals: take from the end
>         size_t z = st.find_first_not_of('0');
>         return z == string::npos ? "0" : st.substr(z);
>     }
> };
> ```

---
[[280-logger-rate-limiter|← Prev]] · [[00-index|All Problems]] · [[282-k-nearest-integers|Next →]]
