---
number: 145
title: "Number of Distinct Substrings in a String"
difficulty: Pro
topics: [Tries, Strings]
tags: [dsa, tries, strings]
status: todo
---
# Number of Distinct Substrings in a String

<span class="badge pro">Pro</span> <span class="badge topic">Tries</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return the number of **distinct substrings** of `s`, **including the empty substring**.

## Examples

> [!example] Example 1
> **Input:** `s = "abab"`
> **Output:** `8`
> **Explanation:** `""`, `a`, `b`, `ab`, `ba`, `aba`, `bab`, `abab`.

> [!example] Example 2
> **Input:** `s = "aaa"`
> **Output:** `4`
> **Explanation:** `""`, `a`, `aa`, `aaa`.

> [!example] Example 3
> **Input:** `s = "abc"`
> **Output:** `7`
> **Explanation:** All 6 non-empty substrings are different, plus the empty one.

## Constraints

- `1 <= s.length <= 1000`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Putting every substring into a hash set works, but building each substring costs O(n), so the total is O(n³).

> [!tip]- Hint 2
> Insert every **suffix** into a trie. Each new trie node created is a new distinct substring (a prefix of some suffix). Answer = nodes created + 1 for the empty string.

## Brute Force

> [!note]- Pseudo Code
> ```
> seen = empty set
> for i from 0 to n-1:
>     for j from i to n-1:
>         seen.add(s[i..j])
> return seen.size + 1          // + empty substring
> ```

> [!info] Complexity
> **Time:** `O(n³)` · **Space:** `O(n³) for stored substrings`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int countDistinctSubstrings(string s) {
>         unordered_set<string> seen;
>         int n = s.size();
>         for (int i = 0; i < n; i++)
>             for (int j = i; j < n; j++)
>                 seen.insert(s.substr(i, j - i + 1));  // O(n) per substring
>         return seen.size() + 1;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> root = new trie node, count = 0
> for i from 0 to n-1:          // insert suffix s[i..]
>     node = root
>     for j from i to n-1:
>         if node has no child s[j]:
>             create it, count += 1
>         node = child s[j]
> return count + 1
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n²) trie nodes`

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
>     struct TrieNode { TrieNode* next[26] = {}; };
> public:
>     int countDistinctSubstrings(string s) {
>         TrieNode* root = new TrieNode();
>         int n = s.size(), count = 0;
>         for (int i = 0; i < n; i++) {
>             TrieNode* node = root;
>             for (int j = i; j < n; j++) {
>                 int c = s[j] - 'a';
>                 if (!node->next[c]) { node->next[c] = new TrieNode(); count++; }  // new distinct substring
>                 node = node->next[c];
>             }
>         }
>         return count + 1;  // + empty substring
>     }
> };
> ```

---
[[144-implement-stack-using-arrays|← Prev]] · [[00-index|All Problems]] · [[146-merge-two-sorted-arrays-without-extra-space|Next →]]
