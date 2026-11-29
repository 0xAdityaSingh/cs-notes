---
number: 222
title: "Permutations of a String"
difficulty: Core
topics: [Recursion & Backtracking, Strings]
tags: [dsa, recursion-backtracking, strings]
status: todo
---
# Permutations of a String

<span class="badge core">Core</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s` (it may contain repeated characters), return all of its **distinct** permutations in **lexicographically sorted** order.

## Examples

> [!example] Example 1
> **Input:** `s = "ABC"`
> **Output:** `["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"]`
> **Explanation:** All 3! orderings are distinct.

> [!example] Example 2
> **Input:** `s = "AAB"`
> **Output:** `["AAB", "ABA", "BAA"]`
> **Explanation:** Swapping the two A's doesn't create a new string.

> [!example] Example 3
> **Input:** `s = "A"`
> **Output:** `["A"]`

## Constraints

- `1 <= s.length <= 8`
- `s` contains uppercase English letters.

## Hints

> [!tip]- Hint 1
> Generate every ordering by swapping characters into each position, and let a `set` remove duplicates and sort them.

> [!tip]- Hint 2
> Sort the characters first, then backtrack with a `used[]` array. Skip `s[i]` if it equals `s[i-1]` and `s[i-1]` is **not** in use right now: that choice was already explored. The output comes out sorted and duplicate-free.

## Brute Force

> [!note]- Pseudo Code
> ```
> results = empty sorted set
> permute(i):
>     if i == n: results.add(s); return
>     for j from i to n-1:
>         swap(s[i], s[j]); permute(i + 1); swap(s[i], s[j])
> permute(0)
> return results as a list
> ```

> [!info] Complexity
> **Time:** `O(n · n!) plus set insertion O(n! · n log n!)` · **Space:** `O(n · n!) for the set`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     void permute(string& s, int i, set<string>& out) {
>         if (i == (int)s.size()) { out.insert(s); return; }
>         for (int j = i; j < (int)s.size(); j++) {
>             swap(s[i], s[j]);
>             permute(s, i + 1, out);
>             swap(s[i], s[j]);
>         }
>     }
> public:
>     vector<string> permutations(string s) {
>         set<string> out;  // removes duplicates and sorts
>         permute(s, 0, out);
>         return vector<string>(out.begin(), out.end());
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort s
> used = array of false; path = ""
> solve():
>     if len(path) == n: result.append(path); return
>     for i from 0 to n-1:
>         if used[i]: continue
>         if i > 0 and s[i] == s[i-1] and not used[i-1]: continue   // duplicate choice
>         used[i] = true; path.push(s[i]); solve(); path.pop(); used[i] = false
> ```

> [!info] Complexity
> **Time:** `O(n · k) where k = number of distinct permutations (≤ n!)` · **Space:** `O(n) recursion + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     void solve(const string& s, vector<bool>& used, string& path, vector<string>& out) {
>         if (path.size() == s.size()) { out.push_back(path); return; }
>         for (int i = 0; i < (int)s.size(); i++) {
>             if (used[i]) continue;
>             if (i > 0 && s[i] == s[i - 1] && !used[i - 1]) continue;  // same letter already tried here
>             used[i] = true; path.push_back(s[i]);
>             solve(s, used, path, out);
>             path.pop_back(); used[i] = false;
>         }
>     }
> public:
>     vector<string> permutations(string s) {
>         sort(s.begin(), s.end());  // sorted input -> sorted output
>         vector<bool> used(s.size(), false);
>         vector<string> out;
>         string path;
>         solve(s, used, path, out);
>         return out;
>     }
> };
> ```

---
[[221-construct-a-bt-from-postorder-and-inorder|← Prev]] · [[00-index|All Problems]] · [[223-walls-and-gates|Next →]]
