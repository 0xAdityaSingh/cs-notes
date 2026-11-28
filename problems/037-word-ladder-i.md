---
number: 37
title: "Word Ladder I"
difficulty: Pro
topics: [Graphs, BFS]
tags: [dsa, graphs, bfs]
status: todo
---
# Word Ladder I

<span class="badge pro">Pro</span> <span class="badge topic">Graphs</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given `beginWord`, `endWord` and a dictionary `wordList`, find the length of the **shortest transformation sequence** from `beginWord` to `endWord` where:
> - Each step changes exactly **one letter**.
> - Every intermediate word must be in `wordList` (`beginWord` doesn't need to be).
>
> Return the number of words in the sequence, or `0` if no sequence exists.

## Examples

> [!example] Example 1
> **Input:** `beginWord = "hit"`, `endWord = "cog"`, `wordList = ["hot","dot","dog","lot","log","cog"]`
> **Output:** `5`
> **Explanation:** `hit → hot → dot → dog → cog`.

> [!example] Example 2
> **Input:** `beginWord = "hit"`, `endWord = "cog"`, `wordList = ["hot","dot","dog","lot","log"]`
> **Output:** `0`
> **Explanation:** `"cog"` isn't in the list.

> [!example] Example 3
> **Input:** `beginWord = "a"`, `endWord = "c"`, `wordList = ["a","b","c"]`
> **Output:** `2`
> **Explanation:** `a → c`.

## Constraints

- `1 <= beginWord.length <= 10`
- `endWord.length == beginWord.length`
- `1 <= wordList.length <= 5000`
- All words are lowercase and the same length.

## Hints

> [!tip]- Hint 1
> Words are nodes; two words share an edge if they differ by one letter. The shortest sequence is a **shortest path**, so use BFS.

> [!tip]- Hint 2
> Comparing every pair of words is slow. Instead, for the current word try all `26 × L` single-letter changes and look each up in a **hash set**, erasing words once visited.

## Brute Force

> [!note]- Pseudo Code
> ```
> queue = [(beginWord, 1)], visited = {beginWord}
> while queue not empty:
>     (word, steps) = queue.pop_front()
>     if word == endWord: return steps
>     for each w in wordList not visited:
>         if w differs from word in exactly one position:
>             visited.add(w), queue.push((w, steps + 1))
> return 0
> ```

> [!info] Complexity
> **Time:** `O(N² · L)` · **Space:** `O(N)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool oneApart(const string& a, const string& b) {
>         int diff = 0;
>         for (int i = 0; i < (int)a.size(); i++) diff += a[i] != b[i];
>         return diff == 1;
>     }
> public:
>     int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
>         vector<bool> visited(wordList.size(), false);
>         queue<pair<string, int>> q;
>         q.push({beginWord, 1});
>         while (!q.empty()) {
>             auto [word, steps] = q.front(); q.pop();
>             if (word == endWord) return steps;
>             for (int i = 0; i < (int)wordList.size(); i++)  // compare against every word
>                 if (!visited[i] && oneApart(word, wordList[i])) {
>                     visited[i] = true;
>                     q.push({wordList[i], steps + 1});
>                 }
>         }
>         return 0;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dict = set(wordList)
> if endWord not in dict: return 0
> queue = [(beginWord, 1)], dict.erase(beginWord)
> while queue not empty:
>     (word, steps) = queue.pop_front()
>     if word == endWord: return steps
>     for each position i, for each letter c:
>         next = word with word[i] = c
>         if next in dict: dict.erase(next), queue.push((next, steps + 1))
> return 0
> ```

> [!info] Complexity
> **Time:** `O(N · L · 26)` · **Space:** `O(N · L)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
>         unordered_set<string> dict(wordList.begin(), wordList.end());
>         if (!dict.count(endWord)) return 0;
>         dict.erase(beginWord);
>         queue<pair<string, int>> q;
>         q.push({beginWord, 1});
>         while (!q.empty()) {
>             auto [word, steps] = q.front(); q.pop();
>             if (word == endWord) return steps;
>             for (int i = 0; i < (int)word.size(); i++) {
>                 char original = word[i];
>                 for (char c = 'a'; c <= 'z'; c++) {
>                     word[i] = c;
>                     if (dict.count(word)) {
>                         dict.erase(word);  // erase = mark visited
>                         q.push({word, steps + 1});
>                     }
>                 }
>                 word[i] = original;
>             }
>         }
>         return 0;
>     }
> };
> ```

---
[[036-sort-an-array-of-0s-1s-and-2s|← Prev]] · [[00-index|All Problems]] · [[038-reverse-ll-in-group-of-given-size-k|Next →]]
