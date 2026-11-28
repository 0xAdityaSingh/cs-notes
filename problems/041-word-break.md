---
number: 41
title: "Word Break"
difficulty: Core
topics: [Dynamic Programming, Strings]
tags: [dsa, dynamic-programming, strings]
status: todo
---
# Word Break

<span class="badge core">Core</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s` and a dictionary `wordDict`, return `true` if `s` can be split into a sequence of one or more dictionary words. Words may be reused.

## Examples

> [!example] Example 1
> **Input:** `s = "leetcode"`, `wordDict = ["leet", "code"]`
> **Output:** `true`
> **Explanation:** `"leet" + "code"`.

> [!example] Example 2
> **Input:** `s = "applepenapple"`, `wordDict = ["apple", "pen"]`
> **Output:** `true`
> **Explanation:** `"apple"` is reused.

> [!example] Example 3
> **Input:** `s = "catsandog"`, `wordDict = ["cats", "dog", "sand", "and", "cat"]`
> **Output:** `false`

## Constraints

- `1 <= s.length <= 300`
- `1 <= wordDict.length <= 1000`
- `1 <= wordDict[i].length <= 20`
- All words are unique and lowercase.

## Hints

> [!tip]- Hint 1
> Try every dictionary word as the first piece, then recurse on what's left. The same suffix gets solved many times.

> [!tip]- Hint 2
> Let `dp[i]` be `true` if `s[0..i-1]` can be segmented. `dp[i]` is true if some `j < i` has `dp[j]` true and `s[j..i-1]` in the dictionary.

## Brute Force

> [!note]- Pseudo Code
> ```
> canBreak(start):
>     if start == n: return true
>     for end from start+1 to n:
>         if s[start..end-1] in dict and canBreak(end): return true
>     return false
> return canBreak(0)
> ```

> [!info] Complexity
> **Time:** `O(2^n)` · **Space:** `O(n) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool canBreak(int start, const string& s, unordered_set<string>& dict) {
>         if (start == (int)s.size()) return true;
>         for (int end = start + 1; end <= (int)s.size(); end++)
>             if (dict.count(s.substr(start, end - start)) && canBreak(end, s, dict))
>                 return true;  // same suffixes get re-solved
>         return false;
>     }
> public:
>     bool wordBreak(string s, vector<string>& wordDict) {
>         unordered_set<string> dict(wordDict.begin(), wordDict.end());
>         return canBreak(0, s, dict);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dp = array of n+1 false, dp[0] = true
> for i from 1 to n:
>     for j from 0 to i-1:
>         if dp[j] and s[j..i-1] in dict:
>             dp[i] = true; break
> return dp[n]
> ```

> [!info] Complexity
> **Time:** `O(n² · L) for substring hashing` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     bool wordBreak(string s, vector<string>& wordDict) {
>         unordered_set<string> dict(wordDict.begin(), wordDict.end());
>         int n = s.size();
>         vector<bool> dp(n + 1, false);  // dp[i]: s[0..i-1] is breakable
>         dp[0] = true;
>         for (int i = 1; i <= n; i++)
>             for (int j = 0; j < i; j++)
>                 if (dp[j] && dict.count(s.substr(j, i - j))) { dp[i] = true; break; }
>         return dp[n];
>     }
> };
> ```

---
[[040-insert-interval|← Prev]] · [[00-index|All Problems]] · [[042-preorder-traversal|Next →]]
