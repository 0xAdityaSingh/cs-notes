---
number: 339
title: "Analyze User Website Visit Pattern"
difficulty: Core
topics: [Hashing, Sorting]
tags: [dsa, hashing, sorting]
status: todo
---
# Analyze User Website Visit Pattern

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> You're given three arrays of the same length: `username[i]` visited `website[i]` at time `timestamp[i]`.
>
> A **pattern** is a list of three websites (not necessarily distinct). A user matches a pattern if they visited those three websites **in that order** (not necessarily consecutively). The **score** of a pattern is the number of distinct users who match it.
>
> Return the pattern with the **highest score**. If several tie, return the **lexicographically smallest** one.

## Examples

> [!example] Example 1
> **Input:** `username = ["joe","joe","joe","james","james","james","james","mary","mary","mary"]`, `timestamp = [1,2,3,4,5,6,7,8,9,10]`, `website = ["home","about","career","home","cart","maps","home","home","about","career"]`
> **Output:** `["home","about","career"]`
> **Explanation:** Joe and Mary both match it (score 2); every other pattern has score 1.

> [!example] Example 2
> **Input:** `username = ["ua","ua","ua","ub","ub","ub"]`, `timestamp = [1,2,3,4,5,6]`, `website = ["a","b","a","a","b","c"]`
> **Output:** `["a","b","a"]`
> **Explanation:** `["a","b","a"]` and `["a","b","c"]` both score 1; the first is smaller.

> [!example] Example 3
> **Input:** `username = ["x","x","x"]`, `timestamp = [3,1,2]`, `website = ["c","a","b"]`
> **Output:** `["a","b","c"]`
> **Explanation:** Visits must be ordered by timestamp, not by array position.

## Constraints

- `3 <= n <= 50`
- `1 <= username[i].length, website[i].length <= 10`
- All `(username[i], timestamp[i])` pairs are unique.
- At least one user visited three or more websites.

## Hints

> [!tip]- Hint 1
> First sort the visits by timestamp and group them per user, so each user has an ordered list of websites.

> [!tip]- Hint 2
> For each user, generate every ordered triple `(i < j < k)` from their list into a **set** (a user counts once per pattern), then count patterns across users in a map. Pick the highest count, breaking ties by the smaller pattern.

## Brute Force

> [!note]- Pseudo Code
> ```
> sites = sorted distinct websites
> best = none
> for a in sites, for b in sites, for c in sites:     // in sorted order
>     score = number of users whose ordered visits contain a, b, c as a subsequence
>     if score > best score: best = [a, b, c]
> return best
> ```

> [!info] Complexity
> **Time:** `O(W³ · n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool contains(const vector<string>& v, const string& a, const string& b, const string& c) {
>         int step = 0;
>         for (const string& w : v) {
>             if (step == 0 && w == a) step = 1;
>             else if (step == 1 && w == b) step = 2;
>             else if (step == 2 && w == c) return true;
>         }
>         return false;
>     }
> public:
>     vector<string> mostVisitedPattern(vector<string>& username, vector<int>& timestamp, vector<string>& website) {
>         int n = username.size();
>         vector<int> idx(n);
>         iota(idx.begin(), idx.end(), 0);
>         sort(idx.begin(), idx.end(), [&](int x, int y) { return timestamp[x] < timestamp[y]; });
>         map<string, vector<string>> visits;
>         for (int i : idx) visits[username[i]].push_back(website[i]);
>         set<string> uniq(website.begin(), website.end());
>         vector<string> sites(uniq.begin(), uniq.end());
>         vector<string> best; int bestScore = 0;
>         for (auto& a : sites) for (auto& b : sites) for (auto& c : sites) {  // sorted order: first max wins ties
>             int score = 0;
>             for (auto& [u, v] : visits) score += contains(v, a, b, c);
>             if (score > bestScore) { bestScore = score; best = {a, b, c}; }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort visits by timestamp, group websites per user
> count = map pattern -> number of users
> for each user:
>     patterns = set of (v[i], v[j], v[k]) for all i < j < k
>     for p in patterns: count[p] += 1
> return the pattern with the largest count (smallest on ties)
> ```

> [!info] Complexity
> **Time:** `O(n log n + U · L³) where L = visits per user` · **Space:** `O(U · L³)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<string> mostVisitedPattern(vector<string>& username, vector<int>& timestamp, vector<string>& website) {
>         int n = username.size();
>         vector<int> idx(n);
>         iota(idx.begin(), idx.end(), 0);
>         sort(idx.begin(), idx.end(), [&](int x, int y) { return timestamp[x] < timestamp[y]; });
>         unordered_map<string, vector<string>> visits;
>         for (int i : idx) visits[username[i]].push_back(website[i]);
>         map<tuple<string, string, string>, int> count;  // ordered, so ties resolve to the smallest
>         for (auto& [u, v] : visits) {
>             set<tuple<string, string, string>> mine;     // each user counts once per pattern
>             for (size_t i = 0; i < v.size(); i++)
>                 for (size_t j = i + 1; j < v.size(); j++)
>                     for (size_t k = j + 1; k < v.size(); k++)
>                         mine.insert({v[i], v[j], v[k]});
>             for (auto& p : mine) count[p]++;
>         }
>         tuple<string, string, string> best; int bestScore = 0;
>         for (auto& [p, c] : count)
>             if (c > bestScore) { bestScore = c; best = p; }
>         return {get<0>(best), get<1>(best), get<2>(best)};
>     }
> };
> ```

---
[[338-the-maze|← Prev]] · [[00-index|All Problems]] · [[340-find-the-smallest-divisor|Next →]]
