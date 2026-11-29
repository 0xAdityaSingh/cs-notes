---
number: 87
title: "Roman to Integer"
difficulty: Basic
topics: [Strings, Hashing]
tags: [dsa, strings, hashing]
status: todo
---
# Roman to Integer

<span class="badge basic">Basic</span> <span class="badge topic">Strings</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Convert a Roman numeral string `s` to an integer. Symbols: `I=1, V=5, X=10, L=50, C=100, D=500, M=1000`.
> - Normally symbols go from largest to smallest and are added.
> - Subtractive pairs: `IV=4, IX=9, XL=40, XC=90, CD=400, CM=900`.

## Examples

> [!example] Example 1
> **Input:** `s = "III"`
> **Output:** `3`
> **Explanation:** `1 + 1 + 1`.

> [!example] Example 2
> **Input:** `s = "LVIII"`
> **Output:** `58`
> **Explanation:** `L = 50, V = 5, III = 3`.

> [!example] Example 3
> **Input:** `s = "MCMXCIV"`
> **Output:** `1994`
> **Explanation:** `M = 1000, CM = 900, XC = 90, IV = 4`.

## Constraints

- `1 <= s.length <= 15`
- `s` is a valid Roman numeral in the range `[1, 3999]`.

## Hints

> [!tip]- Hint 1
> List all 13 tokens (`M, CM, D, CD, C, XC, L, XL, X, IX, V, IV, I`) and greedily match the two-character ones first.

> [!tip]- Hint 2
> Simpler: scan once. If a symbol is **smaller than the next** symbol, subtract it; otherwise add it.

## Brute Force

> [!note]- Pseudo Code
> ```
> tokens = [(M,1000),(CM,900),(D,500),(CD,400),(C,100),(XC,90),(L,50),(XL,40),(X,10),(IX,9),(V,5),(IV,4),(I,1)]
> i = 0, total = 0
> while i < len(s):
>     for (tok, val) in tokens:
>         if s starts with tok at i: total += val, i += len(tok), break
> return total
> ```

> [!info] Complexity
> **Time:** `O(n · 13)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int romanToInt(string s) {
>         const vector<pair<string, int>> tokens = {{"M",1000},{"CM",900},{"D",500},{"CD",400},{"C",100},{"XC",90},
>                                                   {"L",50},{"XL",40},{"X",10},{"IX",9},{"V",5},{"IV",4},{"I",1}};
>         int total = 0;
>         size_t i = 0;
>         while (i < s.size()) {
>             for (auto& [tok, val] : tokens)
>                 if (s.compare(i, tok.size(), tok) == 0) { total += val; i += tok.size(); break; }  // try every token
>         }
>         return total;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> value = {I:1, V:5, X:10, L:50, C:100, D:500, M:1000}
> total = 0
> for i from 0 to n-1:
>     if i + 1 < n and value[s[i]] < value[s[i+1]]: total -= value[s[i]]
>     else: total += value[s[i]]
> return total
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     static int value(char c) {
>         switch (c) {
>             case 'I': return 1;   case 'V': return 5;   case 'X': return 10;  case 'L': return 50;
>             case 'C': return 100; case 'D': return 500; default: return 1000;  // 'M'
>         }
>     }
> public:
>     int romanToInt(string s) {
>         int total = 0;
>         for (size_t i = 0; i < s.size(); i++) {
>             int v = value(s[i]);
>             if (i + 1 < s.size() && v < value(s[i + 1])) total -= v;  // subtractive pair
>             else total += v;
>         }
>         return total;
>     }
> };
> ```

---
[[086-partition-equal-subset-sum|← Prev]] · [[00-index|All Problems]] · [[088-lowest-common-ancestor-in-bt|Next →]]
