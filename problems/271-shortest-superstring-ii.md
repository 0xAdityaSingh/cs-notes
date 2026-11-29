---
number: 271
title: "Shortest Superstring II"
difficulty: Pro
topics: [Strings, Dynamic Programming, KMP]
tags: [dsa, strings, dynamic-programming, kmp]
status: todo
---
# Shortest Superstring II

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">KMP</span>

> [!abstract] Problem
> Given two strings `s1` and `s2`, return the **shortest** string that contains both `s1` and `s2` as substrings. If several shortest strings exist, return any of them.

## Examples

> [!example] Example 1
> **Input:** `s1 = "aba"`, `s2 = "bab"`
> **Output:** `"abab"`
> **Explanation:** `"aba"` ends with `"ba"`, which starts `"bab"`, so they overlap by 2.

> [!example] Example 2
> **Input:** `s1 = "aa"`, `s2 = "aaa"`
> **Output:** `"aaa"`
> **Explanation:** `s2` already contains `s1`.

> [!example] Example 3
> **Input:** `s1 = "abc"`, `s2 = "xyz"`
> **Output:** `"abcxyz"`
> **Explanation:** No overlap, so just concatenate.

## Constraints

- `1 <= s1.length, s2.length <= 10^5`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> If one string contains the other, the longer one is the answer. Otherwise the answer is one string followed by the other, sharing the **longest suffix-prefix overlap**. Try both orders.

> [!tip]- Hint 2
> The longest suffix of `a` that is a prefix of `b` comes straight from the **KMP prefix function** of `b + '#' + a`: its last value.

## Brute Force

> [!note]- Pseudo Code
> ```
> if s1 contains s2: return s1
> if s2 contains s1: return s2
> best = s1 + s2
> for (a, b) in [(s1, s2), (s2, s1)]:
>     for len from min(|a|, |b|) down to 1:
>         if a ends with b[0 .. len-1]:
>             candidate = a + b[len ..]
>             keep candidate if shorter than best
>             break
> return best
> ```

> [!info] Complexity
> **Time:** `O((n + m) · min(n, m))` · **Space:** `O(n + m)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string shortestSuperstring(string s1, string s2) {
>         if (s1.find(s2) != string::npos) return s1;
>         if (s2.find(s1) != string::npos) return s2;
>         string best = s1 + s2;
>         for (int pass = 0; pass < 2; pass++) {
>             const string& a = pass ? s2 : s1;
>             const string& b = pass ? s1 : s2;
>             for (int len = min(a.size(), b.size()); len >= 1; len--)
>                 if (a.compare(a.size() - len, len, b, 0, len) == 0) {  // compares up to len chars
>                     string cand = a + b.substr(len);
>                     if (cand.size() < best.size()) best = cand;
>                     break;
>                 }
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> overlap(a, b):                     // longest suffix of a that is a prefix of b
>     t = b + '#' + a
>     pi = KMP prefix function of t
>     return min(pi[last], |b|)
> if s1 contains s2: return s1       // found via KMP as well
> if s2 contains s1: return s2
> o1 = overlap(s1, s2), o2 = overlap(s2, s1)
> return the shorter of s1 + s2[o1..] and s2 + s1[o2..]
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(n + m)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     vector<int> prefix(const string& t) {
>         vector<int> pi(t.size(), 0);
>         for (size_t i = 1; i < t.size(); i++) {
>             int k = pi[i - 1];
>             while (k > 0 && t[i] != t[k]) k = pi[k - 1];
>             if (t[i] == t[k]) k++;
>             pi[i] = k;
>         }
>         return pi;
>     }
>     bool contains(const string& a, const string& b) {     // KMP search for b in a
>         vector<int> pi = prefix(b + '#' + a);
>         for (size_t i = b.size() + 1; i < pi.size(); i++) if (pi[i] == (int)b.size()) return true;
>         return false;
>     }
>     int overlap(const string& a, const string& b) { return prefix(b + '#' + a).back(); }
> public:
>     string shortestSuperstring(string s1, string s2) {
>         if (contains(s1, s2)) return s1;
>         if (contains(s2, s1)) return s2;
>         string x = s1 + s2.substr(overlap(s1, s2));
>         string y = s2 + s1.substr(overlap(s2, s1));
>         return x.size() <= y.size() ? x : y;
>     }
> };
> ```

---
[[270-basic-calculator-iii|← Prev]] · [[00-index|All Problems]] · [[272-number-of-divisible-triplet-sums|Next →]]
