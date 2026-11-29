---
number: 273
title: "Number of Ways to Build Sturdy Brick Wall"
difficulty: Core
topics: [Dynamic Programming, Bit Manipulation]
tags: [dsa, dynamic-programming, bit-manipulation]
status: todo
---
# Number of Ways to Build Sturdy Brick Wall

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Build a wall that is `height` rows tall and `width` units wide. Each row is a sequence of bricks laid end to end, and each brick has height 1 and a width from the array `bricks` (unlimited supply of each). Bricks can't be rotated.
> - A wall is **sturdy** if adjacent rows never have brick joints at the same position, except at the two ends of the wall.
>
> Return the number of sturdy walls, modulo `10^9 + 7`.

## Examples

> [!example] Example 1
> **Input:** `height = 2`, `width = 3`, `bricks = [1, 2]`
> **Output:** `2`
> **Explanation:** Rows `[1,2]` and `[2,1]` have joints at 1 and 2 respectively, so they alternate. Two walls: `[1,2]/[2,1]` and `[2,1]/[1,2]`.

> [!example] Example 2
> **Input:** `height = 1`, `width = 1`, `bricks = [5]`
> **Output:** `0`
> **Explanation:** No brick fits a width-1 row.

> [!example] Example 3
> **Input:** `height = 3`, `width = 4`, `bricks = [1, 2]`
> **Output:** `2`

## Constraints

- `1 <= height <= 100`
- `1 <= width <= 10`
- `1 <= bricks.length <= 10`
- `1 <= bricks[i] <= 10`
- All brick widths are distinct.

## Hints

> [!tip]- Hint 1
> A row is fully described by the **set of positions** where its joints fall, a bitmask over `1 .. width-1`. Enumerate all possible rows first.

> [!tip]- Hint 2
> Two rows can sit on top of each other if their joint masks share no bit. Then run a DP over height: `ways[row] = sum of ways of compatible rows below`.

## Brute Force

> [!note]- Pseudo Code
> ```
> rows = all joint masks of rows that fill width exactly
> build(level, prev):
>     if level == height: return 1
>     total = 0
>     for r in rows:
>         if level == 0 or (r & prev) == 0: total += build(level + 1, r)
>     return total mod 1e9+7
> return build(0, none)
> ```

> [!info] Complexity
> **Time:** `O(R^height), R = number of rows` · **Space:** `O(height) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     const int MOD = 1e9 + 7;
>     vector<int> rows;
>     void gen(int pos, int mask, int width, vector<int>& bricks) {
>         if (pos == width) { rows.push_back(mask); return; }
>         for (int b : bricks)
>             if (pos + b <= width) gen(pos + b, pos + b < width ? mask | 1 << (pos + b) : mask, width, bricks);
>     }
>     long long build(int level, int prev, int height) {
>         if (level == height) return 1;
>         long long total = 0;
>         for (int r : rows)
>             if (level == 0 || (r & prev) == 0) total += build(level + 1, r, height);  // explores every stack
>         return total % MOD;
>     }
> public:
>     int buildWall(int height, int width, vector<int>& bricks) {
>         rows.clear();
>         gen(0, 0, width, bricks);
>         return (int)build(0, 0, height);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> rows = all joint masks of rows that fill width exactly
> ok[a][b] = (rows[a] & rows[b]) == 0
> ways = array of 1 for each row          // walls of height 1
> repeat height - 1 times:
>     next[b] = sum of ways[a] over all a with ok[a][b]
>     ways = next
> return sum(ways) mod 1e9+7
> ```

> [!info] Complexity
> **Time:** `O(height · R²)` · **Space:** `O(R²)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     const int MOD = 1e9 + 7;
>     vector<int> rows;
>     void gen(int pos, int mask, int width, vector<int>& bricks) {
>         if (pos == width) { rows.push_back(mask); return; }
>         for (int b : bricks)
>             if (pos + b <= width) gen(pos + b, pos + b < width ? mask | 1 << (pos + b) : mask, width, bricks);
>     }
> public:
>     int buildWall(int height, int width, vector<int>& bricks) {
>         rows.clear();
>         gen(0, 0, width, bricks);
>         int R = rows.size();
>         vector<long long> ways(R, 1);
>         for (int level = 1; level < height; level++) {
>             vector<long long> nxt(R, 0);
>             for (int a = 0; a < R; a++)
>                 for (int b = 0; b < R; b++)
>                     if ((rows[a] & rows[b]) == 0) nxt[b] = (nxt[b] + ways[a]) % MOD;  // b sits on a
>             ways = nxt;
>         }
>         long long total = 0;
>         for (long long w : ways) total = (total + w) % MOD;
>         return (int)total;
>     }
> };
> ```

---
[[272-number-of-divisible-triplet-sums|← Prev]] · [[00-index|All Problems]] · [[274-minimum-unique-word-abbreviation|Next →]]
