---
number: 82
title: "Accounts Merge"
difficulty: Core
topics: [Graphs, Disjoint Set Union]
tags: [dsa, graphs, disjoint-set-union]
status: todo
---
# Accounts Merge

<span class="badge core">Core</span> <span class="badge topic">Graphs</span> <span class="badge topic">Disjoint Set Union</span>

> [!abstract] Problem
> Each `accounts[i]` is a list where the first element is a **name** and the rest are **emails** of that account. Two accounts belong to the same person if they share **at least one email** (accounts with the same name may still be different people).
>
> Merge the accounts and return them as `[name, emails in sorted order...]`. The accounts can be returned in any order.

## Examples

> [!example] Example 1
> **Input:** `accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"], ["John","johnsmith@mail.com","john00@mail.com"], ["Mary","mary@mail.com"], ["John","johnnybravo@mail.com"]]`
> **Output:** `[["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"], ["Mary","mary@mail.com"], ["John","johnnybravo@mail.com"]]`
> **Explanation:** The first two accounts share `johnsmith@mail.com`. The last John shares nothing, so stays separate.

> [!example] Example 2
> **Input:** `accounts = [["A","a@x","b@x"], ["A","c@x"], ["A","b@x","c@x"]]`
> **Output:** `[["A","a@x","b@x","c@x"]]`
> **Explanation:** Account 3 links account 1 (via `b@x`) and account 2 (via `c@x`), so all three merge.

> [!example] Example 3
> **Input:** `accounts = [["Bob","bob@x.com"]]`
> **Output:** `[["Bob","bob@x.com"]]`
> **Explanation:** A single account is returned as is.

## Constraints

- `1 <= accounts.length <= 1000`
- `2 <= accounts[i].length <= 10`
- Emails are lowercase with letters, digits, `_`, `.` and `@`.

## Hints

> [!tip]- Hint 1
> Think of accounts as nodes, with an edge between two accounts that share an email. Each connected component is one person.

> [!tip]- Hint 2
> Use **Disjoint Set Union**: map each email to the first account that contained it; when a later account has the same email, union the two accounts. Then group emails by their account's root.

## Brute Force

> [!note]- Pseudo Code
> ```
> groups = list of (name, set of emails), one per account
> repeat until nothing changes:
>     for every pair i < j:
>         if groups[i] and groups[j] share an email:
>             add groups[j]'s emails to groups[i], delete groups[j]
>             restart the scan
> return each group as [name, sorted emails]
> ```

> [!info] Complexity
> **Time:** `O(n² · k) per merge round, O(n³ · k) worst case` · **Space:** `O(n · k)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<string>> accountsMerge(vector<vector<string>>& accounts) {
>         vector<pair<string, set<string>>> g;
>         for (auto& a : accounts) g.push_back({a[0], set<string>(a.begin() + 1, a.end())});
>         bool changed = true;
>         while (changed) {
>             changed = false;
>             for (size_t i = 0; i < g.size() && !changed; i++)
>                 for (size_t j = i + 1; j < g.size() && !changed; j++) {
>                     bool share = false;
>                     for (auto& e : g[j].second) if (g[i].second.count(e)) { share = true; break; }
>                     if (share) {  // merge j into i and rescan from the start
>                         g[i].second.insert(g[j].second.begin(), g[j].second.end());
>                         g.erase(g.begin() + j);
>                         changed = true;
>                     }
>                 }
>         }
>         vector<vector<string>> res;
>         for (auto& [name, emails] : g) {
>             vector<string> row = {name};
>             row.insert(row.end(), emails.begin(), emails.end());  // set is already sorted
>             res.push_back(row);
>         }
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> parent[i] = i for every account
> owner = map email -> first account index containing it
> for each account i, for each email e:
>     if e in owner: union(i, owner[e]) else owner[e] = i
> bucket = map root account -> list of emails
> for (e, i) in owner: bucket[find(i)].append(e)
> return [accounts[root][0]] + sorted(emails) for each bucket
> ```

> [!info] Complexity
> **Time:** `O(N·α(n) + N log N), N = total emails` · **Space:** `O(N)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<int> parent;
>     int find(int x) { return parent[x] == x ? x : parent[x] = find(parent[x]); }
> public:
>     vector<vector<string>> accountsMerge(vector<vector<string>>& accounts) {
>         int n = accounts.size();
>         parent.resize(n);
>         iota(parent.begin(), parent.end(), 0);
>         unordered_map<string, int> owner;  // email -> first account that had it
>         for (int i = 0; i < n; i++)
>             for (size_t j = 1; j < accounts[i].size(); j++) {
>                 auto it = owner.find(accounts[i][j]);
>                 if (it == owner.end()) owner[accounts[i][j]] = i;
>                 else parent[find(i)] = find(it->second);  // shared email: same person
>             }
>         unordered_map<int, vector<string>> bucket;
>         for (auto& [email, i] : owner) bucket[find(i)].push_back(email);
>         vector<vector<string>> res;
>         for (auto& [root, emails] : bucket) {
>             sort(emails.begin(), emails.end());
>             vector<string> row = {accounts[root][0]};
>             row.insert(row.end(), emails.begin(), emails.end());
>             res.push_back(row);
>         }
>         return res;
>     }
> };
> ```

---
[[081-remove-nth-node-from-the-back-of-the-ll|← Prev]] · [[00-index|All Problems]] · [[083-majority-element-i|Next →]]
