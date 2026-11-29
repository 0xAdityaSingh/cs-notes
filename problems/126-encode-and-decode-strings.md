---
number: 126
title: "Encode and Decode Strings"
difficulty: Core
topics: [Strings, Design]
tags: [dsa, strings, design]
status: todo
---
# Encode and Decode Strings

<span class="badge core">Core</span> <span class="badge topic">Strings</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a `Codec` that turns a list of strings into **one string** and back.
> - `encode(strs)` returns a single string.
> - `decode(s)` must return exactly the original list.
> - Strings may contain **any characters**, including digits, `#` and the empty string.

## Examples

> [!example] Example 1
> **Input:** `strs = ["lint", "code", "love", "you"]`
> **Output:** `["lint", "code", "love", "you"]`
> **Explanation:** decode(encode(strs)) gives the list back.

> [!example] Example 2
> **Input:** `strs = ["we", "say", ":", "yes"]`
> **Output:** `["we", "say", ":", "yes"]`
> **Explanation:** Separators inside words must not confuse the decoder.

> [!example] Example 3
> **Input:** `strs = ["", "#", "4#ab"]`
> **Output:** `["", "#", "4#ab"]`
> **Explanation:** Empty strings and strings that look like length prefixes.

## Constraints

- `0 <= strs.length <= 200`
- `0 <= strs[i].length <= 200`
- `strs[i]` may contain any of the 256 ASCII characters.

## Hints

> [!tip]- Hint 1
> A plain delimiter breaks as soon as a word contains it. Either **escape** the delimiter, or avoid needing one.

> [!tip]- Hint 2
> Prefix every word with its **length** and a marker, e.g. `4#lint`. The decoder reads the number, skips the `#`, then takes exactly that many characters.

## Brute Force

> [!note]- Pseudo Code
> ```
> encode: for each word: replace '\' with '\\' and ',' with '\,'; join words with ','; prefix with '!' so [] and [""] differ
> decode: drop the '!'; scan characters:
>     '\' -> take the next character literally
>     ','  -> end of current word
>     else -> append to current word
> ```

> [!info] Complexity
> **Time:** `O(total characters)` · **Space:** `O(total characters)`

> [!warning]- C++ Code
> ```cpp
> class Codec {
> public:
>     string encode(vector<string>& strs) {
>         if (strs.empty()) return "";
>         string out = "!";  // marks a non-empty list, so [""] encodes differently from []
>         for (size_t i = 0; i < strs.size(); i++) {
>             if (i) out += ',';
>             for (char c : strs[i]) {
>                 if (c == '\\' || c == ',') out += '\\';  // escape special characters
>                 out += c;
>             }
>         }
>         return out;
>     }
>     vector<string> decode(string s) {
>         vector<string> res;
>         if (s.empty()) return res;
>         string cur;
>         for (size_t i = 1; i < s.size(); i++) {
>             if (s[i] == '\\') cur += s[++i];
>             else if (s[i] == ',') { res.push_back(cur); cur.clear(); }
>             else cur += s[i];
>         }
>         res.push_back(cur);
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> encode: for each word: out += to_string(len) + '#' + word
> decode: i = 0
>     while i < s.size:
>         j = index of next '#' from i
>         len = number in s[i..j-1]
>         word = s[j+1 .. j+len]; i = j + 1 + len
> ```

> [!info] Complexity
> **Time:** `O(total characters)` · **Space:** `O(total characters)`

> [!success]- C++ Code
> ```cpp
> class Codec {
> public:
>     string encode(vector<string>& strs) {
>         string out;
>         for (const string& w : strs) out += to_string(w.size()) + '#' + w;  // length prefix
>         return out;
>     }
>     vector<string> decode(string s) {
>         vector<string> res;
>         size_t i = 0;
>         while (i < s.size()) {
>             size_t j = s.find('#', i);
>             int len = stoi(s.substr(i, j - i));
>             res.push_back(s.substr(j + 1, len));  // read exactly len characters
>             i = j + 1 + len;
>         }
>         return res;
>     }
> };
> ```

---
[[125-ninjas-training|← Prev]] · [[00-index|All Problems]] · [[127-floyd-warshall-algorithm|Next →]]
