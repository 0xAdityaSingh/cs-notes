---
number: 228
title: "Hand of Straights"
difficulty: Core
topics: [Heaps, Greedy Algorithms, Ordered Sets & Maps]
tags: [dsa, heaps, greedy-algorithms, ordered-sets-maps]
status: todo
---
# Hand of Straights

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Ordered Sets & Maps</span>

> [!abstract] Problem
> Alice has a hand of cards `hand`, where `hand[i]` is the card's value. She wants to rearrange the cards into groups of exactly `groupSize` cards, where each group is `groupSize` **consecutive** values.
>
> Return `true` if this is possible.

## Examples

> [!example] Example 1
> **Input:** `hand = [1, 2, 3, 6, 2, 3, 4, 7, 8]`, `groupSize = 3`
> **Output:** `true`
> **Explanation:** `[1,2,3]`, `[2,3,4]`, `[6,7,8]`.

> [!example] Example 2
> **Input:** `hand = [1, 2, 3, 4, 5]`, `groupSize = 4`
> **Output:** `false`
> **Explanation:** 5 cards can't split into groups of 4.

> [!example] Example 3
> **Input:** `hand = [1]`, `groupSize = 1`
> **Output:** `true`

## Constraints

- `1 <= hand.length <= 10^4`
- `0 <= hand[i] <= 10^9`
- `1 <= groupSize <= hand.length`

## Hints

> [!tip]- Hint 1
> The **smallest** remaining card must start a group, since nothing smaller can come before it.

> [!tip]- Hint 2
> Keep counts in an **ordered map**. Repeatedly take the smallest value `x` with count `c` and remove `c` copies of each of `x, x+1, …, x+groupSize-1`; fail if any count would go negative.

## Brute Force

> [!note]- Pseudo Code
> ```
> if n % groupSize != 0: return false
> sort hand into a list
> while list not empty:
>     x = list[0]
>     for v from x to x + groupSize - 1:
>         find v in the list; if missing return false
>         remove that one occurrence           // O(n) erase
> return true
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isNStraightHand(vector<int>& hand, int groupSize) {
>         if (hand.size() % groupSize) return false;
>         vector<int> cards = hand;
>         sort(cards.begin(), cards.end());
>         while (!cards.empty()) {
>             int x = cards.front();
>             for (int v = x; v < x + groupSize; v++) {
>                 auto it = find(cards.begin(), cards.end(), v);  // linear search + erase
>                 if (it == cards.end()) return false;
>                 cards.erase(it);
>             }
>         }
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if n % groupSize != 0: return false
> count = ordered map value -> occurrences
> for x, c in count (ascending):
>     if c == 0: continue
>     for v from x to x + groupSize - 1:
>         if count[v] < c: return false
>         count[v] -= c
> return true
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool isNStraightHand(vector<int>& hand, int groupSize) {
>         if (hand.size() % groupSize) return false;
>         map<int, int> count;  // ordered: smallest value first
>         for (int x : hand) count[x]++;
>         for (auto& [x, c] : count) {
>             if (c == 0) continue;
>             int need = c;  // every remaining copy of x starts its own group
>             for (int v = x; v < x + groupSize; v++) {
>                 auto it = count.find(v);
>                 if (it == count.end() || it->second < need) return false;
>                 it->second -= need;
>             }
>         }
>         return true;
>     }
> };
> ```

---
[[227-distinct-subsequences|← Prev]] · [[00-index|All Problems]] · [[229-maximum-of-minimums-for-every-window-size|Next →]]
