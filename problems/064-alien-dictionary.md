---
number: 64
title: "Alien Dictionary"
difficulty: Pro
topics: [Graphs, Topological Sort]
tags: [dsa, graphs, topological-sort]
status: todo
---
# Alien Dictionary

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">Topological Sort</span>

> [!abstract] Problem
> An alien language uses lowercase English letters in an unknown order. You're given a list of `words` that is **sorted** according to that language.
>
> Return a string containing every letter that appears in `words`, in **an** order consistent with the list. If no order is consistent, return `""`. Any valid order is accepted.

## Examples

> [!example] Example 1
> **Input:** `words = ["wrt", "wrf", "er", "ett", "rftt"]`
> **Output:** `"wertf"`
> **Explanation:** `wrt < wrf` gives `t < f`; `wrf < er` gives `w < e`; `er < ett` gives `r < t`; `ett < rftt` gives `e < r`.

> [!example] Example 2
> **Input:** `words = ["z", "x", "z"]`
> **Output:** `""`
> **Explanation:** It would need `z < x` and `x < z`: a cycle.

> [!example] Example 3
> **Input:** `words = ["abc", "ab"]`
> **Output:** `""`
> **Explanation:** A longer word can't come before its own prefix.

## Constraints

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 100`
- `words[i]` contains lowercase English letters.

## Hints

> [!tip]- Hint 1
> Comparing two adjacent words, the **first differing letter** tells you one ordering rule. Turn every rule into a directed edge between letters.

> [!tip]- Hint 2
> Then the answer is a **topological sort** of the letters. Watch for two invalid cases: a cycle, and a word followed by its own proper prefix.

## Brute Force

> [!note]- Pseudo Code
> ```
> edges = {}
> for every pair i < j of words:                 // all pairs, not just neighbours
>     find the first differing letter a (in i), b (in j)
>     if none and words[i] longer than words[j]: return ""
>     if found: add edge a -> b
> order = []
> repeat for each letter:
>     find a letter not yet placed with no unplaced letter pointing to it (scan all edges)
>     if none: return ""                          // cycle
>     place it
> return order
> ```

> [!info] Complexity
> **Time:** `O(n² · L + K · E)` · **Space:** `O(K + E)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string alienOrder(vector<string>& words) {
>         set<char> letters;
>         for (auto& w : words) for (char c : w) letters.insert(c);
>         set<pair<char, char>> edges;
>         for (size_t i = 0; i < words.size(); i++)
>             for (size_t j = i + 1; j < words.size(); j++) {  // every pair of words
>                 const string &a = words[i], &b = words[j];
>                 size_t k = 0;
>                 while (k < a.size() && k < b.size() && a[k] == b[k]) k++;
>                 if (k == a.size() || k == b.size()) { if (a.size() > b.size()) return ""; continue; }
>                 edges.insert({a[k], b[k]});
>             }
>         string order;
>         set<char> placed;
>         while (placed.size() < letters.size()) {
>             char pick = 0;
>             for (char c : letters) {
>                 if (placed.count(c)) continue;
>                 bool free = true;
>                 for (auto& e : edges) if (e.second == c && !placed.count(e.first)) { free = false; break; }
>                 if (free) { pick = c; break; }
>             }
>             if (!pick) return "";
>             placed.insert(pick);
>             order += pick;
>         }
>         return order;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> graph, indegree for every letter that appears
> for each adjacent pair (a, b) of words:
>     find the first differing position k
>     if none and a is longer than b: return ""
>     if found and edge a[k] -> b[k] is new: add it, indegree[b[k]] += 1
> Kahn's algorithm over the letters
> return the order if it includes every letter, else ""
> ```

> [!info] Complexity
> **Time:** `O(C) where C = total characters` · **Space:** `O(1) (at most 26 letters, 26² edges)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string alienOrder(vector<string>& words) {
>         unordered_map<char, unordered_set<char>> g;
>         unordered_map<char, int> indegree;
>         for (auto& w : words) for (char c : w) indegree.emplace(c, 0);
>         for (size_t i = 0; i + 1 < words.size(); i++) {  // only neighbours carry new information
>             const string &a = words[i], &b = words[i + 1];
>             size_t k = 0;
>             while (k < a.size() && k < b.size() && a[k] == b[k]) k++;
>             if (k == a.size() || k == b.size()) { if (a.size() > b.size()) return ""; continue; }
>             if (g[a[k]].insert(b[k]).second) indegree[b[k]]++;
>         }
>         queue<char> q;
>         for (auto& [c, d] : indegree) if (d == 0) q.push(c);
>         string order;
>         while (!q.empty()) {
>             char c = q.front(); q.pop();
>             order += c;
>             for (char next : g[c]) if (--indegree[next] == 0) q.push(next);
>         }
>         return order.size() == indegree.size() ? order : "";  // shorter means a cycle
>     }
> };
> ```

---
[[063-single-number-i|← Prev]] · [[00-index|All Problems]] · [[065-merge-two-sorted-lists|Next →]]
