---
number: 336
title: "Shortest Palindrome"
difficulty: Pro
topics: [Strings, KMP]
tags: [dsa, strings, kmp]
status: todo
---
# Shortest Palindrome

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">KMP</span>

> [!abstract] Problem
> Given a string `s`, you may add characters **only in front of it**. Return the **shortest palindrome** you can make this way.

## Examples

> [!example] Example 1
> **Input:** `s = "aacecaaa"`
> **Output:** `"aaacecaaa"`
> **Explanation:** The longest palindromic prefix is `"aacecaa"`; prepend the reversed leftover `"a"`.

> [!example] Example 2
> **Input:** `s = "abcd"`
> **Output:** `"dcbabcd"`
> **Explanation:** Only `"a"` is a palindromic prefix, so `"dcb"` goes in front.

> [!example] Example 3
> **Input:** `s = ""`
> **Output:** `""`
> **Explanation:** An empty string is already a palindrome.

## Constraints

- `0 <= s.length <= 5 * 10^4`
- `s` consists of lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Whatever you prepend must mirror the part of `s` after its **longest palindromic prefix**. So the problem is really: find that prefix.

> [!tip]- Hint 2
> The longest palindromic prefix of `s` is the longest prefix of `s` that is also a suffix of `reverse(s)`. Build `s + "#" + reverse(s)` and take the last value of its **KMP prefix function**.

## Brute Force

> [!note]- Pseudo Code
> ```
> for len from n down to 0:
>     if s[0..len-1] is a palindrome:
>         return reverse(s[len..n-1]) + s
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     bool isPal(const string& s, int len) {
>         for (int i = 0, j = len - 1; i < j; i++, j--)
>             if (s[i] != s[j]) return false;
>         return true;
>     }
> public:
>     string shortestPalindrome(string s) {
>         int n = s.size();
>         for (int len = n; len > 0; len--)
>             if (isPal(s, len)) {  // longest palindromic prefix
>                 string rest = s.substr(len);
>                 reverse(rest.begin(), rest.end());
>                 return rest + s;
>             }
>         return s;  // empty string
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> t = s + "#" + reverse(s)
> pi = KMP prefix function of t
> len = pi[last]               // longest palindromic prefix of s
> return reverse(s[len..n-1]) + s
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string shortestPalindrome(string s) {
>         string rev(s.rbegin(), s.rend());
>         string t = s + "#" + rev;  // '#' stops a match running past s
>         vector<int> pi(t.size(), 0);
>         for (int i = 1; i < (int)t.size(); i++) {
>             int k = pi[i - 1];
>             while (k > 0 && t[i] != t[k]) k = pi[k - 1];
>             if (t[i] == t[k]) k++;
>             pi[i] = k;
>         }
>         int len = t.empty() ? 0 : pi.back();
>         string rest = s.substr(len);
>         reverse(rest.begin(), rest.end());
>         return rest + s;
>     }
> };
> ```

---
[[335-convert-a-number-to-hexadecimal|← Prev]] · [[00-index|All Problems]] · [[337-robot-room-cleaner|Next →]]
