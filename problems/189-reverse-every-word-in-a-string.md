---
number: 189
title: "Reverse Every Word in a String"
difficulty: Core
topics: [Strings]
tags: [dsa, strings]
status: todo
---
# Reverse Every Word in a String

<span class="badge core">Core</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string `s`, return the **words in reverse order**, joined by a single space.
> - A word is a maximal run of non-space characters.
> - The input may have leading, trailing or repeated spaces; the output must have none.

## Examples

> [!example] Example 1
> **Input:** `s = "the sky is blue"`
> **Output:** `"blue is sky the"`

> [!example] Example 2
> **Input:** `s = "  hello world  "`
> **Output:** `"world hello"`
> **Explanation:** Leading and trailing spaces are dropped.

> [!example] Example 3
> **Input:** `s = "a good   example"`
> **Output:** `"example good a"`
> **Explanation:** Repeated spaces collapse to one.

## Constraints

- `1 <= s.length <= 10^4`
- `s` contains English letters, digits and spaces.
- At least one word exists.

## Hints

> [!tip]- Hint 1
> The simple way: split into words, then join them back in reverse order.

> [!tip]- Hint 2
> In place: reverse the whole string, then reverse each word back, while sliding characters left to squeeze out extra spaces.

## Brute Force

> [!note]- Pseudo Code
> ```
> words = split s on spaces, ignoring empty pieces
> result = words joined in reverse order with single spaces
> return result
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) for the word list`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string reverseWords(string s) {
>         vector<string> words;
>         stringstream in(s);
>         string w;
>         while (in >> w) words.push_back(w);  // >> skips any amount of whitespace
>         string out;
>         for (int i = (int)words.size() - 1; i >= 0; i--) out += words[i] + (i ? " " : "");
>         return out;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> reverse the whole string
> write = 0
> for each word (skipping spaces):
>     if write > 0: s[write++] = ' '
>     copy the word to s[write..], then reverse that copied word
> resize s to write
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) extra (in place)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string reverseWords(string s) {
>         reverse(s.begin(), s.end());
>         int n = s.size(), write = 0;
>         for (int i = 0; i < n; i++) {
>             if (s[i] == ' ') continue;
>             if (write > 0) s[write++] = ' ';
>             int start = write;
>             while (i < n && s[i] != ' ') s[write++] = s[i++];  // compact the word leftwards
>             reverse(s.begin() + start, s.begin() + write);   // fix the word's own order
>         }
>         s.resize(write);
>         return s;
>     }
> };
> ```

---
[[188-maximum-sum-increasing-subsequence|← Prev]] · [[00-index|All Problems]] · [[190-detect-a-cycle-in-an-undirected-graph|Next →]]
