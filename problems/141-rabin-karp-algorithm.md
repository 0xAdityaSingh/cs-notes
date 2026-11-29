---
number: 141
title: "Rabin Karp Algorithm"
difficulty: Pro
topics: [Strings, Hashing]
tags: [dsa, strings, hashing]
status: todo
---
# Rabin Karp Algorithm

<span class="badge pro">Pro</span> <span class="badge topic">Strings</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given a text `txt` and a pattern `pat`, return the **0-based starting indices** of every occurrence of `pat` in `txt`, in increasing order.
> - Occurrences may overlap.
> - Use the **Rabin-Karp** idea: compare rolling hashes, and check characters only when the hashes match.

## Examples

> [!example] Example 1
> **Input:** `pat = "aba"`, `txt = "abababa"`
> **Output:** `[0, 2, 4]`
> **Explanation:** Overlapping matches are all reported.

> [!example] Example 2
> **Input:** `pat = "ab"`, `txt = "xyz"`
> **Output:** `[]`
> **Explanation:** The pattern never appears.

> [!example] Example 3
> **Input:** `pat = "aaa"`, `txt = "aaaa"`
> **Output:** `[0, 1]`

## Constraints

- `1 <= pat.length, txt.length <= 10^5`
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Comparing the pattern at every position costs O(n·m). Can you rule out most positions in O(1)?

> [!tip]- Hint 2
> Keep a **rolling hash** of the current window: drop the leftmost character's contribution, shift, add the new character. Only when the window hash equals the pattern hash do you compare characters.

## Brute Force

> [!note]- Pseudo Code
> ```
> result = []
> for i from 0 to n - m:
>     if txt[i .. i+m-1] == pat: result.append(i)
> return result
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> search(string pat, string txt) {
>         int n = txt.size(), m = pat.size();
>         vector<int> result;
>         for (int i = 0; i + m <= n; i++)
>             if (txt.compare(i, m, pat) == 0) result.push_back(i);  // full compare at every position
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> B = 256, MOD = large prime
> hp = hash(pat), hw = hash(txt[0..m-1]), high = B^(m-1) mod MOD
> for i from 0 to n - m:
>     if hp == hw and txt[i..i+m-1] == pat: result.append(i)
>     if i + m < n:
>         hw = ((hw - txt[i]·high)·B + txt[i+m]) mod MOD
> return result
> ```

> [!info] Complexity
> **Time:** `O(n + m) expected` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> search(string pat, string txt) {
>         const long long B = 256, MOD = 1000000007LL;
>         int n = txt.size(), m = pat.size();
>         vector<int> result;
>         if (m > n) return result;
>         long long hp = 0, hw = 0, high = 1;
>         for (int i = 0; i < m - 1; i++) high = high * B % MOD;
>         for (int i = 0; i < m; i++) {
>             hp = (hp * B + pat[i]) % MOD;
>             hw = (hw * B + txt[i]) % MOD;
>         }
>         for (int i = 0; i + m <= n; i++) {
>             if (hp == hw && txt.compare(i, m, pat) == 0) result.push_back(i);  // verify on hash match
>             if (i + m < n) {
>                 hw = (hw - txt[i] * high % MOD + MOD) % MOD;  // drop the left character
>                 hw = (hw * B + txt[i + m]) % MOD;             // add the new right character
>             }
>         }
>         return result;
>     }
> };
> ```

---
[[140-implement-min-heap|← Prev]] · [[00-index|All Problems]] · [[142-largest-bst-in-binary-tree|Next →]]
