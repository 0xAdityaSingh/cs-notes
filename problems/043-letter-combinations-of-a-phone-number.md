---
number: 43
title: "Letter Combinations of a Phone Number"
difficulty: Pro
topics: [Recursion & Backtracking, Strings]
tags: [dsa, recursion-backtracking, strings]
status: todo
---
# Letter Combinations of a Phone Number

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Strings</span>

> [!abstract] Problem
> Given a string of digits `2-9`, return all possible letter combinations they could represent on a phone keypad (`2 → abc`, `3 → def`, ..., `9 → wxyz`). Return them in any order.

## Examples

> [!example] Example 1
> **Input:** `digits = "23"`
> **Output:** `["ad","ae","af","bd","be","bf","cd","ce","cf"]`

> [!example] Example 2
> **Input:** `digits = "2"`
> **Output:** `["a","b","c"]`

> [!example] Example 3
> **Input:** `digits = ""`
> **Output:** `[]`
> **Explanation:** No digits, no combinations.

## Constraints

- `0 <= digits.length <= 4`
- `digits[i]` is in `'2'..'9'`

## Hints

> [!tip]- Hint 1
> Build the answer digit by digit: every combination so far gets extended by each letter of the next digit.

> [!tip]- Hint 2
> **Backtracking** does this without storing intermediate lists: append a letter, recurse on the next digit, then remove the letter.

## Brute Force

> [!note]- Pseudo Code
> ```
> if digits is empty: return []
> result = [""]
> for d in digits:
>     next = []
>     for prefix in result:
>         for letter in keypad[d]: next.append(prefix + letter)
>     result = next
> return result
> ```

> [!info] Complexity
> **Time:** `O(4^n · n)` · **Space:** `O(4^n · n), keeps every partial list`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<string> letterCombinations(string digits) {
>         if (digits.empty()) return {};
>         const string keypad[] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
>         vector<string> result = {""};
>         for (char d : digits) {
>             vector<string> next;  // rebuilds the whole list each digit
>             for (const string& prefix : result)
>                 for (char letter : keypad[d - '0']) next.push_back(prefix + letter);
>             result = next;
>         }
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> solve(i, path):
>     if i == digits.length: result.append(path); return
>     for letter in keypad[digits[i]]:
>         path.push(letter)
>         solve(i + 1, path)
>         path.pop()
> if digits is empty: return []
> solve(0, "")
> ```

> [!info] Complexity
> **Time:** `O(4^n · n)` · **Space:** `O(n) recursion + output`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     const string keypad[10] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
>     void solve(int i, const string& digits, string& path, vector<string>& result) {
>         if (i == (int)digits.size()) { result.push_back(path); return; }
>         for (char letter : keypad[digits[i] - '0']) {
>             path.push_back(letter);
>             solve(i + 1, digits, path, result);
>             path.pop_back();  // undo and try the next letter
>         }
>     }
> public:
>     vector<string> letterCombinations(string digits) {
>         vector<string> result;
>         if (digits.empty()) return result;
>         string path;
>         solve(0, digits, path, result);
>         return result;
>     }
> };
> ```

---
[[042-preorder-traversal|← Prev]] · [[00-index|All Problems]] · [[044-trie-implementation-and-advanced-operations|Next →]]
