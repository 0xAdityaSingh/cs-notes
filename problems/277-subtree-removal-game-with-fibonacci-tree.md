---
number: 277
title: "Subtree Removal Game with Fibonacci Tree"
difficulty: Pro
topics: [Dynamic Programming, Game Theory]
tags: [dsa, dynamic-programming, game-theory]
status: todo
---
# Subtree Removal Game with Fibonacci Tree

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Game Theory</span>

> [!abstract] Problem
> A **Fibonacci tree** `order(n)` is built like this:
> - `order(0)` is the empty tree, and `order(1)` is a single node.
> - `order(n)` is a root whose left subtree is `order(n - 2)` and whose right subtree is `order(n - 1)`.
>
> Alice and Bob play on `order(n)`, Alice first. On each turn a player picks any remaining node and removes it **together with its whole subtree**. The player who is forced to remove the **root** loses. Return `true` if Alice wins with optimal play.

## Examples

> [!example] Example 1
> **Input:** `n = 3`
> **Output:** `true`
> **Explanation:** Alice removes the single node of the left subtree; whatever Bob takes next, Alice can leave Bob with only the root.

> [!example] Example 2
> **Input:** `n = 1`
> **Output:** `false`
> **Explanation:** The tree is just the root, so Alice has to remove it.

> [!example] Example 3
> **Input:** `n = 7`
> **Output:** `false`
> **Explanation:** Every move Alice makes leaves Bob a winning position.

## Constraints

- `1 <= n <= 100`

## Hints

> [!tip]- Hint 1
> Since removing the root loses, nobody removes it while another move exists. So the game is really played on the root's subtrees, like a game of Green Hackenbush with the root as the ground.

> [!tip]- Hint 2
> By the Sprague-Grundy colon principle, a tree's Grundy value is the XOR of (child's Grundy value + 1) over its children: `g(n) = (g(n-1) + 1) XOR (g(n-2) + 1)` with `g(1) = 0`, `g(2) = 1`. Alice wins when `g(n) != 0`, and the zeros repeat every 6.

## Brute Force

> [!note]- Pseudo Code
> ```
> g(1) = 0, g(2) = 1          // g = Grundy value of order(n) with the root as ground
> for k from 3 to n:
>     g(k) = (g(k-1) + 1) XOR (g(k-2) + 1)
> return g(n) != 0
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool findGameWinner(int n) {
>         vector<int> g(max(n + 1, 3), 0);
>         g[1] = 0; g[2] = 1;
>         for (int k = 3; k <= n; k++)
>             g[k] = (g[k - 1] + 1) ^ (g[k - 2] + 1);  // colon principle over the two subtrees
>         return g[n] != 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> // g(n) is 0 exactly when n % 6 == 1 (n = 1, 7, 13, ...)
> return n % 6 != 1
> ```

> [!info] Complexity
> **Time:** `O(1)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool findGameWinner(int n) {
>         return n % 6 != 1;  // losing positions for the first player repeat every 6
>     }
> };
> ```

---
[[276-ternary-expression-parser|← Prev]] · [[00-index|All Problems]] · [[278-check-if-string-is-palindrome-or-not|Next →]]
