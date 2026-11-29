---
number: 303
title: "Sort Characters by Frequency"
difficulty: Core
topics: [Strings, Hashing, Sorting]
tags: [dsa, strings, hashing, sorting]
status: todo
---
# Sort Characters by Frequency

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">Hashing</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given a string `s`, rearrange it so that characters appear in **decreasing order of frequency**, with all copies of a character next to each other. If several answers exist, return any of them.

## Examples

> [!example] Example 1
> **Input:** `s = "tree"`
> **Output:** `"eert"`
> **Explanation:** `e` appears twice; `"eetr"` is also valid.

> [!example] Example 2
> **Input:** `s = "cccaaa"`
> **Output:** `"cccaaa"`
> **Explanation:** `"aaaccc"` is also valid; `"cacaca"` is not (copies must be grouped).

> [!example] Example 3
> **Input:** `s = "Aabb"`
> **Output:** `"bbAa"`
> **Explanation:** Upper and lower case are different characters.

## Constraints

- `1 <= s.length <= 5 * 10^5`
- `s` has English letters and digits.

## Hints

> [!tip]- Hint 1
> Count every character, then sort the string by (count descending, character) so equal characters stay together.

> [!tip]- Hint 2
> Counts are between 1 and `n`, so you can skip sorting: put each character in a **bucket** indexed by its count, then read buckets from `n` down to 1.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = frequency of each character
> sort s by (count[c] descending, then c)      // c breaks ties so copies stay grouped
> return s
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(1) extra (fixed alphabet)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     string frequencySort(string s) {
>         int count[256] = {0};
>         for (unsigned char c : s) count[c]++;
>         sort(s.begin(), s.end(), [&](unsigned char a, unsigned char b) {
>             if (count[a] != count[b]) return count[a] > count[b];
>             return a < b;  // keeps equal characters together
>         });
>         return s;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = frequency of each character
> buckets[f] = characters whose count is f   (f = 1..n)
> out = ""
> for f from n down to 1:
>     for c in buckets[f]: append c, f times
> return out
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     string frequencySort(string s) {
>         int n = s.size();
>         int count[256] = {0};
>         for (unsigned char c : s) count[c]++;
>         vector<string> buckets(n + 1);
>         for (int c = 0; c < 256; c++)
>             if (count[c]) buckets[count[c]].push_back((char)c);
>         string out;
>         for (int f = n; f >= 1; f--)  // highest frequency first
>             for (char c : buckets[f]) out.append(f, c);
>         return out;
>     }
> };
> ```

---
[[302-optimal-account-balancing|← Prev]] · [[00-index|All Problems]] · [[304-shortest-distance-in-a-binary-maze|Next →]]
