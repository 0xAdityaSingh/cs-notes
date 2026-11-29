---
number: 95
title: "Coin Change II"
difficulty: Pro
topics: [Dynamic Programming]
tags: [dsa, dynamic-programming]
status: todo
---
# Coin Change II

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> Given coin denominations `coins` (unlimited supply of each) and an `amount`, return the **number of combinations** that make up exactly `amount`. Order doesn't matter: `1 + 2` and `2 + 1` are the same combination. If no combination works, return `0`.

## Examples

> [!example] Example 1
> **Input:** `amount = 5`, `coins = [1, 2, 5]`
> **Output:** `4`
> **Explanation:** `5`, `2+2+1`, `2+1+1+1`, `1+1+1+1+1`.

> [!example] Example 2
> **Input:** `amount = 3`, `coins = [2]`
> **Output:** `0`
> **Explanation:** Only even amounts can be made.

> [!example] Example 3
> **Input:** `amount = 10`, `coins = [10]`
> **Output:** `1`

## Constraints

- `1 <= coins.length <= 300`
- `1 <= coins[i] <= 5000`, all distinct
- `0 <= amount <= 5000`
- The answer fits in a 32-bit signed integer.

## Hints

> [!tip]- Hint 1
> To avoid counting `1+2` and `2+1` separately, decide coin by coin: at index `i`, either use coin `i` again or move on to coin `i+1`.

> [!tip]- Hint 2
> Bottom-up: `ways[0] = 1`; for each coin `c` (outer loop), for each amount `a` from `c` up, `ways[a] += ways[a - c]`. Putting coins in the outer loop is what makes it count combinations, not orderings.

## Brute Force

> [!note]- Pseudo Code
> ```
> count(i, rem):
>     if rem == 0: return 1
>     if i == len(coins) or rem < 0: return 0
>     return count(i, rem - coins[i]) + count(i + 1, rem)   // use coin i again, or skip it
> return count(0, amount)
> ```

> [!info] Complexity
> **Time:** `O(2^amount) roughly` · **Space:** `O(amount) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     int count(const vector<int>& coins, size_t i, int rem) {
>         if (rem == 0) return 1;
>         if (i == coins.size() || rem < 0) return 0;
>         return count(coins, i, rem - coins[i]) + count(coins, i + 1, rem);  // reuse or move on
>     }
> public:
>     int change(int amount, vector<int>& coins) { return count(coins, 0, amount); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> ways = array of amount+1 zeros, ways[0] = 1
> for c in coins:
>     for a from c to amount:
>         ways[a] += ways[a - c]
> return ways[amount]
> ```

> [!info] Complexity
> **Time:** `O(n · amount)` · **Space:** `O(amount)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int change(int amount, vector<int>& coins) {
>         vector<unsigned long long> ways(amount + 1, 0);  // wide type: intermediate sums can exceed int
>         ways[0] = 1;
>         for (int c : coins)                    // coins outer: combinations, not orderings
>             for (int a = c; a <= amount; a++)
>                 ways[a] += ways[a - c];
>         return (int)ways[amount];
>     }
> };
> ```

---
[[094-next-permutation|← Prev]] · [[00-index|All Problems]] · [[096-maximum-width-of-bt|Next →]]
