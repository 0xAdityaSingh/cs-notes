---
number: 290
title: "Meeting Scheduler"
difficulty: Core
topics: [Greedy Algorithms, Two Pointers, Sorting]
tags: [dsa, greedy-algorithms, two-pointers, sorting]
status: todo
---
# Meeting Scheduler

<span class="badge core">Core</span> <span class="badge topic">Greedy Algorithms</span> <span class="badge topic">Two Pointers</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> You're given the free time slots of two people, `slots1` and `slots2`, each as `[start, end]`, and a meeting `duration`. Return the **earliest** time slot `[start, start + duration]` that works for both people. If there's none, return an empty array.
> - Slots of the **same person** never overlap, but they aren't necessarily sorted.

## Examples

> [!example] Example 1
> **Input:** `slots1 = [[10,50],[60,120],[140,210]]`, `slots2 = [[0,15],[60,70]]`, `duration = 8`
> **Output:** `[60, 68]`
> **Explanation:** `[10,15]` overlaps but is only 5 long; `[60,70]` fits 8.

> [!example] Example 2
> **Input:** same slots, `duration = 12`
> **Output:** `[]`
> **Explanation:** No common window is 12 long.

> [!example] Example 3
> **Input:** `slots1 = [[60,120],[10,50]]`, `slots2 = [[0,15],[60,70]]`, `duration = 5`
> **Output:** `[10, 15]`
> **Explanation:** Unsorted input; the earliest window of length 5 is `[10, 15]`.

## Constraints

- `1 <= slots1.length, slots2.length <= 10^4`
- `0 <= start < end <= 10^9`
- `1 <= duration <= 10^6`

## Hints

> [!tip]- Hint 1
> Comparing every slot of person 1 with every slot of person 2 finds all overlaps; keep the one with the earliest start that's long enough.

> [!tip]- Hint 2
> Sort both lists by start and walk them with **two pointers**. The overlap of the current pair is `[max(starts), min(ends)]`. Advance the pointer whose slot ends first, since it can't overlap anything later.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = none
> for a in slots1, for b in slots2:
>     s = max(a.start, b.start), e = min(a.end, b.end)
>     if e - s >= duration and (best is none or s < best): best = s
> return best is none ? [] : [best, best + duration]
> ```

> [!info] Complexity
> **Time:** `O(n · m)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> minAvailableDuration(vector<vector<int>>& slots1, vector<vector<int>>& slots2, int duration) {
>         long long best = LLONG_MAX;
>         for (auto& a : slots1)
>             for (auto& b : slots2) {
>                 long long s = max(a[0], b[0]), e = min(a[1], b[1]);
>                 if (e - s >= duration) best = min(best, s);
>             }
>         if (best == LLONG_MAX) return {};
>         return {(int)best, (int)(best + duration)};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort slots1 and slots2 by start
> i = 0, j = 0
> while i < n and j < m:
>     s = max(slots1[i].start, slots2[j].start)
>     e = min(slots1[i].end, slots2[j].end)
>     if e - s >= duration: return [s, s + duration]
>     if slots1[i].end < slots2[j].end: i += 1 else: j += 1
> return []
> ```

> [!info] Complexity
> **Time:** `O(n log n + m log m)` · **Space:** `O(1) extra (sorting in place)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> minAvailableDuration(vector<vector<int>>& slots1, vector<vector<int>>& slots2, int duration) {
>         sort(slots1.begin(), slots1.end());
>         sort(slots2.begin(), slots2.end());
>         size_t i = 0, j = 0;
>         while (i < slots1.size() && j < slots2.size()) {
>             int s = max(slots1[i][0], slots2[j][0]), e = min(slots1[i][1], slots2[j][1]);
>             if (e - s >= duration) return {s, s + duration};
>             if (slots1[i][1] < slots2[j][1]) i++;  // this slot can't overlap anything later
>             else j++;
>         }
>         return {};
>     }
> };
> ```

---
[[289-check-if-a-number-is-power-of-2-or-not|← Prev]] · [[00-index|All Problems]] · [[291-max-stack|Next →]]
