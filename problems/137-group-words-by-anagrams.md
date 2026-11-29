---
number: 137
title: "Group Words by Anagrams"
difficulty: Core
topics: [Hashing, Strings]
tags: [dsa, hashing, strings]
status: todo
---
# Group Words by Anagrams

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given an array of strings `strs`, group the words that are **anagrams** of each other (same letters, same counts, any order). Return the groups in any order; words inside a group can be in any order too.

## Examples

> [!example] Example 1
> **Input:** `strs = ["eat","tea","tan","ate","nat","bat"]`
> **Output:** `[["bat"],["nat","tan"],["ate","eat","tea"]]`

> [!example] Example 2
> **Input:** `strs = [""]`
> **Output:** `[[""]]`
> **Explanation:** The empty string is its own group.

> [!example] Example 3
> **Input:** `strs = ["a"]`
> **Output:** `[["a"]]`

## Constraints

- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- `strs[i]` contains only lowercase English letters.

## Hints

> [!tip]- Hint 1
> Two words are anagrams exactly when their **sorted** letters are equal. Comparing each new word against every existing group works but is slow.

> [!tip]- Hint 2
> Use the sorted word (or a 26-letter **count signature**) as a **hash map key**, and append each word to its key's group.

## Brute Force

> [!note]- Pseudo Code
> ```
> groups = []                       // list of (sortedKey, words)
> for w in strs:
>     key = sorted(w)
>     find a group with the same key by scanning all groups
>     if found: append w; else: add a new group (key, [w])
> return the word lists
> ```

> [!info] Complexity
> **Time:** `O(n² · k)` · **Space:** `O(n · k)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<string>> groupAnagrams(vector<string>& strs) {
>         vector<pair<string, vector<string>>> groups;
>         for (auto& w : strs) {
>             string key = w;
>             sort(key.begin(), key.end());
>             bool placed = false;
>             for (auto& g : groups)            // linear scan over existing groups
>                 if (g.first == key) { g.second.push_back(w); placed = true; break; }
>             if (!placed) groups.push_back({key, {w}});
>         }
>         vector<vector<string>> res;
>         for (auto& g : groups) res.push_back(g.second);
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> map = empty hash map: signature -> words
> for w in strs:
>     sig = 26 letter counts of w, as a string
>     map[sig].append(w)
> return all values of map
> ```

> [!info] Complexity
> **Time:** `O(n · k)` · **Space:** `O(n · k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<string>> groupAnagrams(vector<string>& strs) {
>         unordered_map<string, vector<string>> groups;
>         for (auto& w : strs) {
>             string sig(26, 0);
>             for (char c : w) sig[c - 'a']++;  // letter counts identify the anagram class
>             groups[sig].push_back(w);
>         }
>         vector<vector<string>> res;
>         for (auto& [k, v] : groups) res.push_back(v);
>         return res;
>     }
> };
> ```

---
[[136-palindrome-partitioning|← Prev]] · [[00-index|All Problems]] · [[138-find-the-repeating-and-missing-number|Next →]]
