---
number: 215
title: "Maximum Points on a Line"
difficulty: Pro
topics: [Hashing, Mathematics]
tags: [dsa, hashing, mathematics]
status: todo
---
# Maximum Points on a Line

<span class="badge pro">Pro</span> <span class="badge topic">Hashing</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Given an array `points` where `points[i] = [x, y]` is a point on the plane, return the **maximum number of points that lie on the same straight line**.
> - All points are distinct.

## Examples

> [!example] Example 1
> **Input:** `points = [[1, 1], [2, 2], [3, 3]]`
> **Output:** `3`
> **Explanation:** All on `y = x`.

> [!example] Example 2
> **Input:** `points = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]`
> **Output:** `4`
> **Explanation:** `(1,4), (2,3), (3,2), (4,1)` lie on `x + y = 5`.

> [!example] Example 3
> **Input:** `points = [[0, 0]]`
> **Output:** `1`
> **Explanation:** A single point.

## Constraints

- `1 <= points.length <= 300`
- `-10^4 <= x, y <= 10^4`
- All points are distinct.

## Hints

> [!tip]- Hint 1
> Any two points define a line. For each pair, count how many points are collinear using the **cross product** (exact integer arithmetic, no floating-point slopes). That's O(n³).

> [!tip]- Hint 2
> Fix one point as the anchor and group every other point by the **reduced slope** to it: `(dy / g, dx / g)` with `g = gcd(dy, dx)` and a normalised sign. The biggest group + 1 is the best line through that anchor.

## Brute Force

> [!note]- Pseudo Code
> ```
> if n <= 2: return n
> best = 2
> for each pair (i, j):
>     count = 0
>     for each point k:
>         if cross(p[j] - p[i], p[k] - p[i]) == 0: count += 1
>     best = max(best, count)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxPoints(vector<vector<int>>& points) {
>         int n = points.size();
>         if (n <= 2) return n;
>         int best = 2;
>         for (int i = 0; i < n; i++)
>             for (int j = i + 1; j < n; j++) {
>                 long long dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
>                 int count = 0;
>                 for (int k = 0; k < n; k++) {
>                     long long ex = points[k][0] - points[i][0], ey = points[k][1] - points[i][1];
>                     if (dx * ey - dy * ex == 0) count++;  // collinear with the line i-j
>                 }
>                 best = max(best, count);
>             }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> best = min(n, 1)
> for each anchor i:
>     slopes = hash map
>     for each j > i:
>         dx = xj - xi, dy = yj - yi, g = gcd(dx, dy)
>         dx /= g, dy /= g
>         normalise sign so dx > 0, or dx == 0 and dy > 0
>         slopes[(dy, dx)] += 1
>         best = max(best, slopes[(dy, dx)] + 1)
> return best
> ```

> [!info] Complexity
> **Time:** `O(n² · log C)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int maxPoints(vector<vector<int>>& points) {
>         int n = points.size(), best = min(n, 1);
>         for (int i = 0; i < n; i++) {
>             map<pair<int, int>, int> slopes;
>             for (int j = i + 1; j < n; j++) {
>                 int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
>                 int g = gcd(abs(dx), abs(dy));
>                 dx /= g; dy /= g;
>                 if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }  // one key per direction
>                 best = max(best, ++slopes[{dy, dx}] + 1);
>             }
>         }
>         return best;
>     }
> };
> ```

---
[[214-shortest-path-to-get-food|← Prev]] · [[00-index|All Problems]] · [[216-boundary-traversal|Next →]]
