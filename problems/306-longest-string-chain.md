---
number: 306
title: "Longest String Chain"
difficulty: Core
topics: [Dynamic Programming, Strings, Hashing]
tags: [dsa, dynamic-programming, strings, hashing]
status: todo
---
# Longest String Chain

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Word `a` is a **predecessor** of word `b` if you can insert **exactly one** letter anywhere in `a` (without reordering the others) to get `b`.
>
> A **word chain** is a sequence `w1, w2, ..., wk` where each word is a predecessor of the next. Given a list of `words`, return the length of the **longest** possible chain. A single word is a chain of length 1.

## Examples

> [!example] Example 1
> **Input:** `words = ["a", "b", "ba", "bca", "bda", "bdca"]`
> **Output:** `4`
> **Explanation:** `a → ba → bda → bdca`.

> [!example] Example 2
> **Input:** `words = ["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]`
> **Output:** `5`
> **Explanation:** `xb → xbc → cxbc → pcxbc → pcxbcf`.

> [!example] Example 3
> **Input:** `words = ["abcd", "dbqca"]`
> **Output:** `1`
> **Explanation:** `dbqca` reorders letters, so neither word extends the other.

## Constraints

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 16`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> A chain only ever grows by one letter at a time, so process words in order of **length**.

> [!tip]- Hint 2
> For each word, delete each of its letters in turn: if the shorter word was seen, `best[word] = max(best[word], best[shorter] + 1)`. A hash map gives the lookup.

## Brute Force

> [!note]- Pseudo Code
> ```
> isPred(a, b): len(b) == len(a) + 1 and b with one letter removed equals a
> chain(w): 1 + max(chain(x) for every word x with isPred(w, x)), or 1 if none
> return max over all words w of chain(w)
> ```

> [!info] Complexity
> **Time:** `O(n² · L) per level, exponential overall without memo` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool isPred(const string& a, const string& b) {
>         if (b.size() != a.size() + 1) return false;
>         size_t i = 0, j = 0;
>         while (j < b.size()) {
>             if (i < a.size() && a[i] == b[j]) i++;
>             j++;
>         }
>         return i == a.size();
>     }
>     int chain(int w, vector<string>& words) {
>         int best = 1;
>         for (int x = 0; x < (int)words.size(); x++)  // try every possible next word
>             if (isPred(words[w], words[x])) best = max(best, 1 + chain(x, words));
>         return best;
>     }
> public:
>     int longestStrChain(vector<string>& words) {
>         int best = 0;
>         for (int w = 0; w < (int)words.size(); w++) best = max(best, chain(w, words));
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort words by length
> best = empty hash map
> for w in words:
>     best[w] = 1
>     for each position i in w:
>         prev = w without w[i]
>         if prev in best: best[w] = max(best[w], best[prev] + 1)
> return max value in best
> ```

> [!info] Complexity
> **Time:** `O(n log n + n · L²)` · **Space:** `O(n · L)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int longestStrChain(vector<string>& words) {
>         sort(words.begin(), words.end(), [](const string& a, const string& b) { return a.size() < b.size(); });
>         unordered_map<string, int> best;  // word -> longest chain ending at it
>         int ans = 0;
>         for (const string& w : words) {
>             int cur = 1;
>             for (size_t i = 0; i < w.size(); i++) {
>                 string prev = w.substr(0, i) + w.substr(i + 1);  // delete one letter
>                 auto it = best.find(prev);
>                 if (it != best.end()) cur = max(cur, it->second + 1);
>             }
>             best[w] = cur;
>             ans = max(ans, cur);
>         }
>         return ans;
>     }
> };
> ```

---
[[305-maximum-points-you-can-obtain-from-cards|← Prev]] · [[00-index|All Problems]] · [[307-count-of-subarrays-with-sum-divisible-by-k|Next →]]
