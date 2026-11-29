---
number: 295
title: "Word Ladder II"
difficulty: Pro
topics: [Graphs, BFS, Backtracking]
tags: [dsa, graphs, bfs, backtracking]
status: todo
---
# Word Ladder II

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span> <span class="badge topic">Backtracking</span>

> [!abstract] Problem
> Given `beginWord`, `endWord` and a dictionary `wordList`, return **all shortest transformation sequences** from `beginWord` to `endWord`, where each step changes exactly one letter and every word after `beginWord` must be in `wordList`.
> - Return the sequences in any order; return `[]` if there is none.

## Examples

> [!example] Example 1
> **Input:** `beginWord = "hit"`, `endWord = "cog"`, `wordList = ["hot","dot","dog","lot","log","cog"]`
> **Output:** `[["hit","hot","dot","dog","cog"], ["hit","hot","lot","log","cog"]]`
> **Explanation:** Both have 5 words; no shorter sequence exists.

> [!example] Example 2
> **Input:** `beginWord = "hit"`, `endWord = "cog"`, `wordList = ["hot","dot","dog","lot","log"]`
> **Output:** `[]`
> **Explanation:** `"cog"` isn't in the dictionary.

> [!example] Example 3
> **Input:** `beginWord = "a"`, `endWord = "c"`, `wordList = ["a","b","c"]`
> **Output:** `[["a","c"]]`
> **Explanation:** One change is enough.

## Constraints

- `1 <= beginWord.length <= 5`
- `endWord.length == beginWord.length`
- `1 <= wordList.length <= 500`
- All words are lowercase, the same length, and unique.

## Hints

> [!tip]- Hint 1
> Shortest sequences come from BFS. The catch is that you need **every** shortest path, not just its length, so a word can be reached from several parents on the same level.

> [!tip]- Hint 2
> BFS level by level and record, for each word, all parents one level above it. Stop after the level that reaches `endWord`, then backtrack from `endWord` through the parent lists to build every path.

## Brute Force

> [!note]- Pseudo Code
> ```
> queue = [[beginWord]], dict = set(wordList), answer = []
> while queue not empty and answer is empty:
>     usedThisLevel = {}
>     repeat queue.size times:
>         path = queue.pop_front(); last = path.back
>         if last == endWord: answer.append(path); continue
>         for each one-letter change next of last that is in dict:
>             queue.push(path + [next]); usedThisLevel.add(next)
>     remove usedThisLevel from dict        // later levels can't use them
> return answer
> ```

> [!info] Complexity
> **Time:** `O(paths × L × 26): stores every partial path` · **Space:** `O(total length of all partial paths)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<vector<string>> findLadders(string beginWord, string endWord, vector<string>& wordList) {
>         unordered_set<string> dict(wordList.begin(), wordList.end());
>         vector<vector<string>> answer;
>         queue<vector<string>> q;
>         q.push({beginWord});
>         dict.erase(beginWord);
>         while (!q.empty() && answer.empty()) {
>             vector<string> used;
>             for (int sz = q.size(); sz > 0; sz--) {
>                 vector<string> path = q.front(); q.pop();
>                 string last = path.back();
>                 if (last == endWord) { answer.push_back(path); continue; }
>                 for (size_t i = 0; i < last.size(); i++) {
>                     string next = last;
>                     for (char c = 'a'; c <= 'z'; c++) {
>                         next[i] = c;
>                         if (!dict.count(next)) continue;
>                         path.push_back(next);
>                         q.push(path);  // copies the whole path
>                         path.pop_back();
>                         used.push_back(next);
>                     }
>                 }
>             }
>             for (auto& w : used) dict.erase(w);  // only after the whole level
>         }
>         return answer;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dict = set(wordList); if endWord not in dict: return []
> parents = map word -> list of parent words
> level = {beginWord}; remove beginWord from dict
> while level not empty and endWord not reached:
>     remove every word of level from dict
>     next = {}
>     for word in level:
>         for each one-letter change w in dict:
>             parents[w].append(word); next.add(w)
>     level = next
> backtrack from endWord following parents back to beginWord,
> reversing each finished path
> ```

> [!info] Complexity
> **Time:** `O(N × L × 26 + number of answer paths × path length)` · **Space:** `O(N × L)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     unordered_map<string, vector<string>> parents;
>     void collect(const string& w, const string& begin, vector<string>& path, vector<vector<string>>& out) {
>         path.push_back(w);
>         if (w == begin) out.push_back(vector<string>(path.rbegin(), path.rend()));
>         else for (auto& p : parents[w]) collect(p, begin, path, out);
>         path.pop_back();
>     }
> public:
>     vector<vector<string>> findLadders(string beginWord, string endWord, vector<string>& wordList) {
>         unordered_set<string> dict(wordList.begin(), wordList.end());
>         vector<vector<string>> out;
>         if (!dict.count(endWord)) return out;
>         parents.clear();
>         unordered_set<string> level = {beginWord};
>         dict.erase(beginWord);
>         bool found = false;
>         while (!level.empty() && !found) {
>             for (auto& w : level) dict.erase(w);  // a word belongs to its first level only
>             unordered_set<string> next;
>             for (const string& word : level) {
>                 string w = word;
>                 for (size_t i = 0; i < w.size(); i++) {
>                     char orig = w[i];
>                     for (char c = 'a'; c <= 'z'; c++) {
>                         w[i] = c;
>                         if (!dict.count(w)) continue;
>                         parents[w].push_back(word);  // every parent on the shortest level
>                         next.insert(w);
>                         if (w == endWord) found = true;
>                     }
>                     w[i] = orig;
>                 }
>             }
>             level = next;
>         }
>         if (!found) return out;
>         vector<string> path;
>         collect(endWord, beginWord, path, out);
>         return out;
>     }
> };
> ```

---
[[294-reverse-a-string-i|← Prev]] · [[00-index|All Problems]] · [[296-highest-occurring-element-in-an-array|Next →]]
