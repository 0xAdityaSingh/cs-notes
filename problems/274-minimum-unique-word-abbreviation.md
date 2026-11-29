---
number: 274
title: "Minimum Unique Word Abbreviation"
difficulty: Pro
topics: [Bit Manipulation, Strings, Backtracking]
tags: [dsa, bit-manipulation, strings, backtracking]
status: todo
---
# Minimum Unique Word Abbreviation

<span class="badge pro">Pro</span> <span class="badge topic">Bit Manipulation</span> <span class="badge topic">Strings</span> <span class="badge topic">Backtracking</span>

> [!abstract] Problem
> An **abbreviation** of a word replaces any number of non-adjacent groups of letters with their lengths. For example `"apple"` can become `"a4"`, `"1p3"` or `"5"`. The **length** of an abbreviation counts each kept letter as 1 and each number as 1, so `"a4"` has length 2.
>
> Given a `target` string and a `dictionary`, return an abbreviation of `target` with the **shortest possible length** that is **not** also a valid abbreviation of any dictionary word. If several exist, return any.

## Examples

> [!example] Example 1
> **Input:** `target = "apple"`, `dictionary = ["blade"]`
> **Output:** `"a4"`
> **Explanation:** `"5"` also abbreviates `"blade"`, but `"a4"` doesn't, since `"blade"` starts with `b`.

> [!example] Example 2
> **Input:** `target = "apple"`, `dictionary = ["plain", "amber", "blade"]`
> **Output:** `"1p3"`
> **Explanation:** Every length-2 abbreviation also fits a dictionary word; `"1p3"` (or `"ap3"`, `"a3e"`, `"2p2"`, `"3le"`, `"3l1"`) does not.

> [!example] Example 3
> **Input:** `target = "apple"`, `dictionary = []`
> **Output:** `"5"`
> **Explanation:** Nothing to conflict with.

## Constraints

- `1 <= target.length <= 21`
- `0 <= dictionary.length <= 1000`
- `log₂(n) + m <= 21` when `dictionary` is non-empty
- Lowercase English letters only.

## Hints

> [!tip]- Hint 1
> Only dictionary words with the **same length** as `target` can share an abbreviation. For each, compute a bitmask of positions where its letter differs from `target`.

> [!tip]- Hint 2
> An abbreviation is a set of **kept** positions (a mask). It's unique when it keeps at least one differing position of every word: `(keep & diff) != 0`. Try masks and keep the shortest valid one.

## Brute Force

> [!note]- Pseudo Code
> ```
> for every keep-mask over target positions:
>     abbr = build abbreviation (kept letters, runs of dropped letters as numbers)
>     if no same-length dictionary word matches abbr (check letter by letter):
>         candidates.append(abbr)
> return the candidate with the smallest abbreviation length
> ```

> [!info] Complexity
> **Time:** `O(2^m · m · |D|)` · **Space:** `O(2^m · m)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     string abbr(const string& t, int keep) {
>         string s; int run = 0;
>         for (int i = 0; i < (int)t.size(); i++) {
>             if (keep >> i & 1) { if (run) s += to_string(run), run = 0; s += t[i]; }
>             else run++;
>         }
>         if (run) s += to_string(run);
>         return s;
>     }
>     bool matches(const string& w, const string& a) {   // does abbreviation a describe word w?
>         size_t i = 0, j = 0;
>         while (i < w.size() && j < a.size()) {
>             if (isdigit((unsigned char)a[j])) { int n = 0; while (j < a.size() && isdigit((unsigned char)a[j])) n = n * 10 + (a[j++] - '0'); i += n; }
>             else if (w[i++] != a[j++]) return false;
>         }
>         return i == w.size() && j == a.size();
>     }
>     int len(const string& a) {
>         int L = 0;
>         for (size_t j = 0; j < a.size(); j++) if (!isdigit((unsigned char)a[j]) || j == 0 || !isdigit((unsigned char)a[j - 1])) L++;
>         return L;
>     }
> public:
>     string minAbbreviation(string target, vector<string>& dictionary) {
>         int m = target.size();
>         string best;
>         for (int keep = 0; keep < (1 << m); keep++) {
>             string a = abbr(target, keep);
>             bool unique = true;
>             for (auto& w : dictionary) if (matches(w, a)) { unique = false; break; }  // full string match per word
>             if (unique && (best.empty() || len(a) < len(best))) best = a;
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> diffs = []
> for w in dictionary with |w| == m:
>     diffs.append(mask of positions where w[i] != target[i])
> best = none
> for keep from 0 to 2^m - 1:
>     if every d in diffs has (keep & d) != 0:
>         L = abbreviation length of keep      // kept bits + runs of zeros
>         if L < best length: best = keep
> return abbreviation built from best
> ```

> [!info] Complexity
> **Time:** `O(2^m · |D|)` · **Space:** `O(|D|)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     int m;
>     int abbrLen(int keep) {
>         int L = 0;
>         for (int i = 0; i < m; i++)
>             if (keep >> i & 1) L++;
>             else if (i == 0 || (keep >> (i - 1) & 1)) L++;   // start of a dropped run
>         return L;
>     }
>     string abbr(const string& t, int keep) {
>         string s; int run = 0;
>         for (int i = 0; i < m; i++) {
>             if (keep >> i & 1) { if (run) s += to_string(run), run = 0; s += t[i]; }
>             else run++;
>         }
>         if (run) s += to_string(run);
>         return s;
>     }
> public:
>     string minAbbreviation(string target, vector<string>& dictionary) {
>         m = target.size();
>         vector<int> diffs;
>         for (auto& w : dictionary) {
>             if ((int)w.size() != m) continue;
>             int d = 0;
>             for (int i = 0; i < m; i++) if (w[i] != target[i]) d |= 1 << i;
>             diffs.push_back(d);
>         }
>         int best = (1 << m) - 1, bestLen = m;
>         for (int keep = 0; keep < (1 << m); keep++) {
>             int L = abbrLen(keep);
>             if (L >= bestLen) continue;
>             bool ok = true;
>             for (int d : diffs) if (!(keep & d)) { ok = false; break; }  // must keep a differing letter of every word
>             if (ok) best = keep, bestLen = L;
>         }
>         return abbr(target, best);
>     }
> };
> ```

---
[[273-number-of-ways-to-build-sturdy-brick-wall|← Prev]] · [[00-index|All Problems]] · [[275-number-of-beautiful-integers-in-the-range|Next →]]
