---
number: 28
title: "Course Schedule I"
difficulty: Pro
topics: [Graphs, Topological Sort]
tags: [dsa, graphs, topological-sort]
status: todo
---
# Course Schedule I

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Topological Sort</span>

> [!abstract] Problem
> There are `numCourses` courses labelled `0` to `numCourses - 1`. `prerequisites[i] = [a, b]` means you must take course `b` before course `a`.
>
> Return `true` if you can finish all courses, i.e. the prerequisite graph has **no cycle**.

## Examples

> [!example] Example 1
> **Input:** `numCourses = 2`, `prerequisites = [[1, 0]]`
> **Output:** `true`
> **Explanation:** Take 0, then 1.

> [!example] Example 2
> **Input:** `numCourses = 2`, `prerequisites = [[1, 0], [0, 1]]`
> **Output:** `false`
> **Explanation:** 0 and 1 depend on each other.

> [!example] Example 3
> **Input:** `numCourses = 3`, `prerequisites = []`
> **Output:** `true`
> **Explanation:** No dependencies.

## Constraints

- `1 <= numCourses <= 2000`
- `0 <= prerequisites.length <= 5000`
- All pairs are distinct.

## Hints

> [!tip]- Hint 1
> Model courses as nodes and `b → a` as a directed edge. You can finish everything exactly when the graph is a DAG.

> [!tip]- Hint 2
> **Kahn's algorithm**: repeatedly take a course with in-degree `0` and remove its edges. If you process all `numCourses` courses, there's no cycle.

## Brute Force

> [!note]- Pseudo Code
> ```
> build graph b -> a
> for each course s:
>     run DFS from s's neighbours
>     if the DFS ever reaches s again: return false
> return true
> ```

> [!info] Complexity
> **Time:** `O(V · (V + E))` · **Space:** `O(V + E)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool reaches(int node, int target, vector<vector<int>>& g, vector<bool>& seen) {
>         if (node == target) return true;
>         if (seen[node]) return false;
>         seen[node] = true;
>         for (int next : g[node])
>             if (reaches(next, target, g, seen)) return true;
>         return false;
>     }
> public:
>     bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
>         vector<vector<int>> g(numCourses);
>         for (auto& p : prerequisites) g[p[1]].push_back(p[0]);
>         for (int s = 0; s < numCourses; s++) {
>             vector<bool> seen(numCourses, false);  // fresh search per course
>             for (int next : g[s])
>                 if (reaches(next, s, g, seen)) return false;  // s is on a cycle
>         }
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> build graph b -> a and indegree[]
> queue = all courses with indegree 0
> done = 0
> while queue not empty:
>     c = queue.pop_front(), done += 1
>     for next in graph[c]:
>         indegree[next] -= 1
>         if indegree[next] == 0: queue.push(next)
> return done == numCourses
> ```

> [!info] Complexity
> **Time:** `O(V + E)` · **Space:** `O(V + E)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
>         vector<vector<int>> g(numCourses);
>         vector<int> indegree(numCourses, 0);
>         for (auto& p : prerequisites) {
>             g[p[1]].push_back(p[0]);
>             indegree[p[0]]++;
>         }
>         queue<int> q;
>         for (int i = 0; i < numCourses; i++)
>             if (indegree[i] == 0) q.push(i);
>         int done = 0;
>         while (!q.empty()) {
>             int c = q.front(); q.pop();
>             done++;
>             for (int next : g[c])
>                 if (--indegree[next] == 0) q.push(next);  // all its prerequisites are done
>         }
>         return done == numCourses;
>     }
> };
> ```

---
[[027-median-of-2-sorted-arrays|← Prev]] · [[00-index|All Problems]] · [[029-diameter-of-binary-tree|Next →]]
