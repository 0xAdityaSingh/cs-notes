---
number: 58
title: "Course Schedule II"
difficulty: Pro
topics: [Graphs, Topological Sort]
tags: [dsa, graphs, topological-sort]
status: todo
---
# Course Schedule II

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Topological Sort</span>

> [!abstract] Problem
> There are `numCourses` courses labelled `0` to `numCourses - 1`. `prerequisites[i] = [a, b]` means you must take course `b` before course `a`.
>
> Return **any** order in which you can take all the courses. If it's impossible (the prerequisites contain a cycle), return an **empty** array.

## Examples

> [!example] Example 1
> **Input:** `numCourses = 2`, `prerequisites = [[1, 0]]`
> **Output:** `[0, 1]`

> [!example] Example 2
> **Input:** `numCourses = 4`, `prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]`
> **Output:** `[0, 1, 2, 3]` or `[0, 2, 1, 3]`
> **Explanation:** Course 3 needs both 1 and 2, which both need 0.

> [!example] Example 3
> **Input:** `numCourses = 2`, `prerequisites = [[1, 0], [0, 1]]`
> **Output:** `[]`
> **Explanation:** 0 and 1 depend on each other.

## Constraints

- `1 <= numCourses <= 2000`
- `0 <= prerequisites.length <= numCourses * (numCourses - 1)`
- All pairs are distinct.

## Hints

> [!tip]- Hint 1
> A course can be taken once all of its prerequisites are taken. Repeatedly pick any such course.

> [!tip]- Hint 2
> That's a **topological sort**. With Kahn's algorithm, keep a queue of courses whose in-degree is 0; taking a course lowers its dependents' in-degrees. If fewer than `numCourses` courses get taken, there's a cycle.

## Brute Force

> [!note]- Pseudo Code
> ```
> taken = set(), order = []
> repeat numCourses times:
>     find any course not taken whose prerequisites are all taken (scan every course and edge)
>     if none: return []            // cycle
>     take it: append to order
> return order
> ```

> [!info] Complexity
> **Time:** `O(V · (V + E))` · **Space:** `O(V + E)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
>         vector<bool> taken(numCourses, false);
>         vector<int> order;
>         for (int round = 0; round < numCourses; round++) {
>             int pick = -1;
>             for (int c = 0; c < numCourses && pick == -1; c++) {
>                 if (taken[c]) continue;
>                 bool ready = true;
>                 for (auto& p : prerequisites)  // rescan every edge for every candidate
>                     if (p[0] == c && !taken[p[1]]) { ready = false; break; }
>                 if (ready) pick = c;
>             }
>             if (pick == -1) return {};
>             taken[pick] = true;
>             order.push_back(pick);
>         }
>         return order;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> build graph b -> a and indegree[]
> queue = all courses with indegree 0
> order = []
> while queue not empty:
>     c = pop front, append c to order
>     for each next in graph[c]:
>         indegree[next] -= 1
>         if indegree[next] == 0: push next
> return order if order.size == numCourses else []
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
>         vector<vector<int>> g(numCourses);
>         vector<int> indegree(numCourses, 0), order;
>         for (auto& p : prerequisites) { g[p[1]].push_back(p[0]); indegree[p[0]]++; }
>         queue<int> q;
>         for (int c = 0; c < numCourses; c++) if (indegree[c] == 0) q.push(c);
>         while (!q.empty()) {
>             int c = q.front(); q.pop();
>             order.push_back(c);
>             for (int next : g[c]) if (--indegree[next] == 0) q.push(next);
>         }
>         if ((int)order.size() != numCourses) return {};  // cycle left some courses blocked
>         return order;
>     }
> };
> ```

---
[[057-sliding-window-maximum|← Prev]] · [[00-index|All Problems]] · [[059-find-the-duplicate-number|Next →]]
