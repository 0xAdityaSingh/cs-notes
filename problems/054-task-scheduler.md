---
number: 54
title: "Task Scheduler"
difficulty: Core
topics: [Heaps, Greedy Algorithms]
tags: [dsa, heaps, greedy-algorithms]
status: todo
---
# Task Scheduler

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Greedy Algorithms</span>

> [!abstract] Problem
> A CPU must run a list of `tasks`, each labelled with a letter `A`–`Z`. Each task takes one unit of time. Between two runs of the **same** task there must be at least `n` units of time, during which the CPU runs other tasks or stays **idle**.
>
> Return the **minimum** number of time units needed to finish all tasks.

## Examples

> [!example] Example 1
> **Input:** `tasks = ["A","A","A","B","B","B"]`, `n = 2`
> **Output:** `8`
> **Explanation:** `A B idle A B idle A B`.

> [!example] Example 2
> **Input:** `tasks = ["A","A","A","B","B","B"]`, `n = 0`
> **Output:** `6`
> **Explanation:** No cooldown, so no idle slots.

> [!example] Example 3
> **Input:** `tasks = ["A","A","A","A","A","A","B","C","D","E","F","G"]`, `n = 2`
> **Output:** `16`
> **Explanation:** `A B C A D E A F G A idle idle A idle idle A`.

## Constraints

- `1 <= tasks.length <= 10^4`
- `tasks[i]` is an uppercase English letter.
- `0 <= n <= 100`

## Hints

> [!tip]- Hint 1
> Simulate: at each time unit, run the available task (not cooling down) with the **most remaining copies**. If none is available, idle.

> [!tip]- Hint 2
> The most frequent task decides the shape. With `maxCount` copies of it, you need `maxCount - 1` blocks of length `n + 1`, plus one slot for each task that also has `maxCount` copies. The answer is that, or `tasks.length` if larger.

## Brute Force

> [!note]- Pseudo Code
> ```
> remaining[c] = count of each task, nextFree[c] = 0
> time = 0
> while tasks remain:
>     pick c with remaining[c] > 0 and nextFree[c] <= time, maximising remaining[c]
>     if found: remaining[c] -= 1, nextFree[c] = time + n + 1
>     time += 1            // ran c, or idled
> return time
> ```

> [!info] Complexity
> **Time:** `O(T · 26) where T = answer` · **Space:** `O(26)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int leastInterval(vector<char>& tasks, int n) {
>         int remaining[26] = {0}, nextFree[26] = {0}, left = tasks.size(), time = 0;
>         for (char c : tasks) remaining[c - 'A']++;
>         while (left > 0) {
>             int best = -1;
>             for (int c = 0; c < 26; c++)  // greedy: most copies left among available tasks
>                 if (remaining[c] > 0 && nextFree[c] <= time && (best == -1 || remaining[c] > remaining[best]))
>                     best = c;
>             if (best != -1) { remaining[best]--; nextFree[best] = time + n + 1; left--; }
>             time++;
>         }
>         return time;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count each task
> maxCount = largest count
> numMax = number of tasks with count == maxCount
> return max(tasks.length, (maxCount - 1) * (n + 1) + numMax)
> ```

> [!info] Complexity
> **Time:** `O(T) for counting` · **Space:** `O(26)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int leastInterval(vector<char>& tasks, int n) {
>         int count[26] = {0};
>         for (char c : tasks) count[c - 'A']++;
>         int maxCount = *max_element(count, count + 26);
>         int numMax = count_if(count, count + 26, [&](int c) { return c == maxCount; });
>         int frame = (maxCount - 1) * (n + 1) + numMax;  // idle-filled skeleton around the busiest task
>         return max((int)tasks.size(), frame);
>     }
> };
> ```

---
[[053-check-for-balanced-binary-tree|← Prev]] · [[00-index|All Problems]] · [[055-lca-in-bst|Next →]]
