---
number: 191
title: "Longest Word with All Prefixes"
difficulty: Core
topics: [Tries]
tags: [dsa, tries]
status: todo
---
# Longest Word with All Prefixes

<span class="badge core">Core</span> <span class="badge topic">Tries</span>

> [!abstract] Problem
> Given a list of `words`, find the **longest word** such that **every prefix** of it is also in the list.
> - If several words tie on length, return the **lexicographically smallest**.
> - If no word qualifies, return `"None"`.

## Examples

> [!example] Example 1
> **Input:** `words = ["n", "ni", "nin", "ninj", "ninja", "ninga"]`
> **Output:** `"ninja"`
> **Explanation:** `ninga` fails: `ning` is missing.

> [!example] Example 2
> **Input:** `words = ["ab", "bc"]`
> **Output:** `"None"`
> **Explanation:** `a` and `b` are missing.

> [!example] Example 3
> **Input:** `words = ["a", "b", "ab", "ba"]`
> **Output:** `"ab"`
> **Explanation:** `ab` and `ba` both qualify; `ab` is smaller.

## Constraints

- `1 <= words.length <= 10^5`
- `1 <= words[i].length <= 10^5`
- Total characters `<= 10^5`; lowercase letters only.

## Hints

> [!tip]- Hint 1
> Put all words in a hash set and, for each word, check each of its prefixes.

> [!tip]- Hint 2
> Insert every word into a **trie**. A word qualifies if every node along its path is marked as the end of a word.

## Brute Force

> [!note]- Pseudo Code
> ```
> set = all words
> best = ""
> for w in words:
>     if every prefix w[0..k] (k = 1..len) is in set:
>         if len(w) > len(best) or (equal and w < best): best = w
> return best == "" ? "None" : best
> ```

> [!info] Complexity
> **Time:** `O(Σ L²) (building each prefix)` · **Space:** `O(Σ L)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string completeString(vector<string>& words) {
>         unordered_set<string> all(words.begin(), words.end());
>         string best;
>         for (const string& w : words) {
>             bool ok = true;
>             for (int k = 1; k <= (int)w.size() && ok; k++)
>                 ok = all.count(w.substr(0, k));  // builds every prefix
>             if (ok && (w.size() > best.size() || (w.size() == best.size() && w < best))) best = w;
>         }
>         return best.empty() ? "None" : best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> insert all words into a trie (mark word ends)
> for w in words:
>     walk w in the trie; fail if any node on the path is not a word end
>     keep the longest (then smallest) passing word
> return best or "None"
> ```

> [!info] Complexity
> **Time:** `O(Σ L)` · **Space:** `O(Σ L) trie`

> [!success]- C++ Code
> ```cpp
> /*
> class Node {
> public:
>     int val;
>     vector<Node*> neighbors;
>     Node(int v) : val(v) {}
> };
> */
> class Solution {
>     struct Node { Node* next[26] = {}; bool end = false; };
> public:
>     string completeString(vector<string>& words) {
>         Node* root = new Node();
>         for (const string& w : words) {
>             Node* cur = root;
>             for (char c : w) {
>                 if (!cur->next[c - 'a']) cur->next[c - 'a'] = new Node();
>                 cur = cur->next[c - 'a'];
>             }
>             cur->end = true;
>         }
>         string best;
>         for (const string& w : words) {
>             Node* cur = root; bool ok = true;
>             for (char c : w) {
>                 cur = cur->next[c - 'a'];
>                 if (!cur->end) { ok = false; break; }  // this prefix is not a word
>             }
>             if (ok && (w.size() > best.size() || (w.size() == best.size() && w < best))) best = w;
>         }
>         return best.empty() ? "None" : best;
>     }
> };
> ```

---
[[190-detect-a-cycle-in-an-undirected-graph|← Prev]] · [[00-index|All Problems]] · [[192-detect-a-cycle-in-a-directed-graph|Next →]]
