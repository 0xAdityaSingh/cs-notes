---
number: 44
title: "Trie Implementation and Advanced Operations"
difficulty: Core
topics: [Tries, Strings]
tags: [dsa, tries, strings]
status: todo
---
# Trie Implementation and Advanced Operations

<span class="badge core">Core</span> <span class="badge topic">Tries</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Implement a Trie that supports **duplicates** and deletion:
> - `insert(word)`: insert `word` (it may be inserted more than once).
> - `countWordsEqualTo(word)`: how many times `word` is in the trie.
> - `countWordsStartingWith(prefix)`: how many stored words start with `prefix`.
> - `erase(word)`: remove one occurrence of `word` (it's guaranteed to exist).

## Examples

> [!example] Example 1
> **Input:** `insert("apple")`, `insert("apple")`, `countWordsEqualTo("apple")`, `countWordsStartingWith("app")`
> **Output:** `2, 2`

> [!example] Example 2
> **Input:** then `erase("apple")`, `countWordsEqualTo("apple")`, `countWordsStartingWith("app")`
> **Output:** `1, 1`

> [!example] Example 3
> **Input:** then `erase("apple")`, `countWordsStartingWith("app")`
> **Output:** `0`

## Constraints

- `1 <= word.length, prefix.length <= 2000`
- Lowercase English letters only.
- At most `3 * 10^4` calls.
- `erase` is only called on words that exist.

## Hints

> [!tip]- Hint 1
> A hash map of word counts handles `insert`, `erase` and `countWordsEqualTo`, but prefix counts need a scan.

> [!tip]- Hint 2
> In each trie node store `endCount` (words ending here) and `prefixCount` (words passing through). Insert increments both along the path; erase decrements them.

## Brute Force

> [!note]- Pseudo Code
> ```
> counts = hash map word -> count
> insert(w):  counts[w] += 1
> countWordsEqualTo(w): return counts[w]
> countWordsStartingWith(p): sum counts[w] for every w starting with p
> erase(w):   counts[w] -= 1
> ```

> [!info] Complexity
> **Time:** `prefix query O(N·L), others O(L)` · **Space:** `O(N·L)`

> [!warning]- C++ Code
> ```cpp
> class Trie {
>     unordered_map<string, int> counts;
> public:
>     void insert(string word) { counts[word]++; }
>     int countWordsEqualTo(string word) {
>         auto it = counts.find(word);
>         return it == counts.end() ? 0 : it->second;
>     }
>     int countWordsStartingWith(string prefix) {
>         int total = 0;
>         for (auto& [w, c] : counts)  // scans every distinct word
>             if (w.compare(0, prefix.size(), prefix) == 0) total += c;
>         return total;
>     }
>     void erase(string word) {
>         if (--counts[word] == 0) counts.erase(word);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> node: children[26], endCount, prefixCount
> insert(w):  walk/create nodes for w, prefixCount += 1 on each; endCount += 1 at the end
> countWordsEqualTo(w): walk w; return node ? node.endCount : 0
> countWordsStartingWith(p): walk p; return node ? node.prefixCount : 0
> erase(w):   walk w, prefixCount -= 1 on each; endCount -= 1 at the end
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
>         int endCount = 0, prefixCount = 0;
>     };
>     TrieNode* root = new TrieNode();
>
>     TrieNode* walk(const string& s) {
>         TrieNode* cur = root;
>         for (char c : s) {
>             cur = cur->children[c - 'a'];
>             if (!cur) return nullptr;
>         }
>         return cur;
>     }
> public:
>     void insert(string word) {
>         TrieNode* cur = root;
>         for (char c : word) {
>             if (!cur->children[c - 'a']) cur->children[c - 'a'] = new TrieNode();
>             cur = cur->children[c - 'a'];
>             cur->prefixCount++;  // one more word passes through here
>         }
>         cur->endCount++;
>     }
>     int countWordsEqualTo(string word) {
>         TrieNode* node = walk(word);
>         return node ? node->endCount : 0;
>     }
>     int countWordsStartingWith(string prefix) {
>         TrieNode* node = walk(prefix);
>         return node ? node->prefixCount : 0;
>     }
>     void erase(string word) {
>         TrieNode* cur = root;
>         for (char c : word) {
>             cur = cur->children[c - 'a'];
>             cur->prefixCount--;
>         }
>         cur->endCount--;
>     }
> };
> ```

---
[[043-letter-combinations-of-a-phone-number|← Prev]] · [[00-index|All Problems]] · [[045-construct-a-bt-from-preorder-and-inorder|Next →]]
