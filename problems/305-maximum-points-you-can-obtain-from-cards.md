---
number: 305
title: "Maximum Points You Can Obtain from Cards"
difficulty: Core
topics: [Arrays, Sliding Window]
tags: [dsa, arrays, sliding-window]
status: todo
---
# Maximum Points You Can Obtain from Cards

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sliding Window</span>

> [!abstract] Problem
> Cards are laid out in a row with points `cardPoints[i]`. In each step you take one card from **either the start or the end** of the row. You must take exactly `k` cards. Return the **maximum total points** you can get.

## Examples

> [!example] Example 1
> **Input:** `cardPoints = [1, 2, 3, 4, 5, 6, 1]`, `k = 3`
> **Output:** `12`
> **Explanation:** Take the three cards on the right: `1 + 6 + 5`.

> [!example] Example 2
> **Input:** `cardPoints = [2, 2, 2]`, `k = 2`
> **Output:** `4`
> **Explanation:** Any two cards give 4.

> [!example] Example 3
> **Input:** `cardPoints = [9, 7, 7, 9, 7, 7, 9]`, `k = 7`
> **Output:** `55`
> **Explanation:** You take every card.

## Constraints

- `1 <= cardPoints.length <= 10^5`
- `1 <= cardPoints[i] <= 10^4`
- `1 <= k <= cardPoints.length`

## Hints

> [!tip]- Hint 1
> Whatever order you take cards in, you end up with some `i` cards from the start and `k − i` from the end. There are only `k + 1` such splits.

> [!tip]- Hint 2
> Start with all `k` cards from the left, then repeatedly give back the rightmost left card and take one more from the right end, updating the sum in O(1) each time.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i in 0..k:                       // i cards from the left, k - i from the right
>     total = sum of first i cards + sum of last k - i cards
>     best = max(best, total)
> return best
> ```

> [!info] Complexity
> **Time:** `O(k²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxScore(vector<int>& cardPoints, int k) {
>         int n = cardPoints.size(), best = 0;
>         for (int i = 0; i <= k; i++) {
>             int total = 0;
>             for (int a = 0; a < i; a++) total += cardPoints[a];                // left part
>             for (int b = 0; b < k - i; b++) total += cardPoints[n - 1 - b];    // right part
>             best = max(best, total);
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> total = sum of the first k cards; best = total
> for i from 1 to k:
>     total -= cardPoints[k - i]        // give back a left card
>     total += cardPoints[n - i]        // take a right card
>     best = max(best, total)
> return best
> ```

> [!info] Complexity
> **Time:** `O(k)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxScore(vector<int>& cardPoints, int k) {
>         int n = cardPoints.size(), total = 0;
>         for (int i = 0; i < k; i++) total += cardPoints[i];  // all k from the left
>         int best = total;
>         for (int i = 1; i <= k; i++) {
>             total += cardPoints[n - i] - cardPoints[k - i];  // swap one left card for one right card
>             best = max(best, total);
>         }
>         return best;
>     }
> };
> ```

---
[[304-shortest-distance-in-a-binary-maze|← Prev]] · [[00-index|All Problems]] · [[306-longest-string-chain|Next →]]
