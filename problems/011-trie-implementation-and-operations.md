---
number: 11
title: "Trie Implementation and Operations"
difficulty: Core
topics: [Tries, Strings]
tags: [dsa, tries, strings]
status: todo
---
# Trie Implementation and Operations

<span class="badge core">Core</span> <span class="badge topic">Tries</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Implement a **Trie** (prefix tree) with:
> - `insert(word)`: add `word` to the trie.
> - `search(word)`: return `true` if `word` was inserted.
> - `startsWith(prefix)`: return `true` if any inserted word starts with `prefix`.

## Examples

> [!example] Example 1
> **Input:** `insert("apple")`, `search("apple")`, `search("app")`, `startsWith("app")`
> **Output:** `true, false, true`
> **Explanation:** `"app"` is a prefix, not an inserted word.

> [!example] Example 2
> **Input:** `insert("app")`, `search("app")`
> **Output:** `true`
> **Explanation:** Now `"app"` is a full word.

> [!example] Example 3
> **Input:** `startsWith("b")` on an empty trie
> **Output:** `false`
> **Explanation:** Nothing inserted yet.

## Constraints

- `1 <= word.length, prefix.length <= 2000`
- Words contain lowercase English letters only.
- At most `3 * 10^4` calls in total.

## Hints

> [!tip]- Hint 1
> Storing all words in a list makes `startsWith` scan every word. Words that share a prefix can share storage.

> [!tip]- Hint 2
> Each trie node has 26 child pointers and an `isEnd` flag. Walk one character at a time, creating children on insert.

## Brute Force

> [!note]- Pseudo Code
> ```
> words = empty set
> insert(word):     words.add(word)
> search(word):     return word in words
> startsWith(p):    for w in words: if w begins with p: return true
>                   return false
> ```

> [!info] Complexity
> **Time:** `insert/search O(L), startsWith O(N·L)` · **Space:** `O(N·L)`

> [!warning]- C++ Code
> ```cpp
> class Trie {
>     unordered_set<string> words;
> public:
>     void insert(string word) { words.insert(word); }
>     bool search(string word) { return words.count(word); }
>     bool startsWith(string prefix) {
>         for (const string& w : words)
>             if (w.compare(0, prefix.size(), prefix) == 0) return true;  // scan every word
>         return false;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> node: children[26], isEnd
>
> insert(word):
>     cur = root
>     for c in word:
>         if cur.children[c] is null: create it
>         cur = cur.children[c]
>     cur.isEnd = true
>
> walk(s): follow s from root, return the last node or null
> search(word):  node = walk(word); return node != null and node.isEnd
> startsWith(p): return walk(p) != null
> ```

> [!info] Complexity
> **Time:** `O(L) per operation` · **Space:** `O(total characters inserted)`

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
> class Trie {
>     struct TrieNode {
>         TrieNode* children[26] = {};
>         bool isEnd = false;
>     };
>     TrieNode* root = new TrieNode();
>
>     TrieNode* walk(const string& s) {
>         TrieNode* cur = root;
>         for (char c : s) {
>             if (!cur->children[c - 'a']) return nullptr;
>             cur = cur->children[c - 'a'];
>         }
>         return cur;
>     }
> public:
>     void insert(string word) {
>         TrieNode* cur = root;
>         for (char c : word) {
>             if (!cur->children[c - 'a']) cur->children[c - 'a'] = new TrieNode();
>             cur = cur->children[c - 'a'];
>         }
>         cur->isEnd = true;
>     }
>     bool search(string word) {
>         TrieNode* node = walk(word);
>         return node && node->isEnd;
>     }
>     bool startsWith(string prefix) { return walk(prefix) != nullptr; }
> };
> ```

---
[[010-merge-intervals|← Prev]] · [[00-index|All Problems]] · [[012-kadanes-algorithm|Next →]]
