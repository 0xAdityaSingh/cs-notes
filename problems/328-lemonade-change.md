---
number: 328
title: "Lemonade Change"
difficulty: Core
topics: [Greedy Algorithms]
tags: [dsa, greedy-algorithms]
status: todo
---
# Lemonade Change

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> Lemonade costs `$5`. Customers queue up and pay one at a time with a `$5`, `$10` or `$20` bill, given in `bills`. You start with no change, and each customer must receive correct change.
>
> Return `true` if you can give every customer correct change.

## Examples

> [!example] Example 1
> **Input:** `bills = [5, 5, 5, 10, 20]`
> **Output:** `true`
> **Explanation:** The last customer gets one $10 and one $5 back.

> [!example] Example 2
> **Input:** `bills = [5, 5, 10, 10, 20]`
> **Output:** `false`
> **Explanation:** For the $20 you hold only two $10s and need $15.

> [!example] Example 3
> **Input:** `bills = [10]`
> **Output:** `false`
> **Explanation:** No change at the start.

## Constraints

- `1 <= bills.length <= 10^5`
- `bills[i]` is `5`, `10` or `20`

## Hints

> [!tip]- Hint 1
> $20 bills are never useful as change, so only the counts of $5 and $10 matter.

> [!tip]- Hint 2
> For $15 change, prefer **$10 + $5** over **three $5s**: $5 bills are more flexible, so keep them for later.

## Brute Force

> [!note]- Pseudo Code
> ```
> held = empty list of bills
> for b in bills:
>     need = b - 5
>     while need > 0:
>         take the largest held bill <= need (scan the list); if none: return false
>         remove it, need -= its value
>     held.append(b)
> return true
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool lemonadeChange(vector<int>& bills) {
>         vector<int> held;
>         for (int b : bills) {
>             int need = b - 5;
>             while (need > 0) {
>                 int pick = -1;
>                 for (int i = 0; i < (int)held.size(); i++)  // scan every held bill
>                     if (held[i] <= need && (pick == -1 || held[i] > held[pick])) pick = i;
>                 if (pick == -1) return false;
>                 need -= held[pick];
>                 held.erase(held.begin() + pick);
>             }
>             held.push_back(b);
>         }
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> fives = 0, tens = 0
> for b in bills:
>     if b == 5: fives += 1
>     else if b == 10:
>         if fives == 0: return false
>         fives -= 1, tens += 1
>     else:                                  // $20, need $15
>         if tens > 0 and fives > 0: tens -= 1, fives -= 1
>         else if fives >= 3: fives -= 3
>         else: return false
> return true
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool lemonadeChange(vector<int>& bills) {
>         int fives = 0, tens = 0;
>         for (int b : bills) {
>             if (b == 5) fives++;
>             else if (b == 10) {
>                 if (!fives) return false;
>                 fives--; tens++;
>             } else {
>                 if (tens && fives) { tens--; fives--; }  // keep $5s when possible
>                 else if (fives >= 3) fives -= 3;
>                 else return false;
>             }
>         }
>         return true;
>     }
> };
> ```

---
[[327-count-good-numbers|← Prev]] · [[00-index|All Problems]] · [[329-fruit-into-baskets|Next →]]
