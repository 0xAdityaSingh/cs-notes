---
number: 270
title: "Basic Calculator III"
difficulty: Pro
topics: [Stack & Queues, Strings, Recursion]
tags: [dsa, stack-queues, strings, recursion]
status: todo
---
# Basic Calculator III

<span class="badge pro">Pro</span> <span class="badge topic">Stack & Queues</span> <span class="badge topic">Strings</span> <span class="badge topic">Recursion</span>

> [!abstract] Problem
> Implement a calculator that evaluates a string expression `s` containing **non-negative integers**, the operators `+`, `-`, `*`, `/`, parentheses and spaces.
> - `*` and `/` bind tighter than `+` and `-`; operators of equal precedence go left to right.
> - Integer division **truncates toward zero**.
> - The expression is always valid, and every intermediate result fits in a 32-bit integer.

## Examples

> [!example] Example 1
> **Input:** `s = "1+1"`
> **Output:** `2`

> [!example] Example 2
> **Input:** `s = "6-4/2"`
> **Output:** `4`
> **Explanation:** `4/2 = 2`, then `6 - 2`.

> [!example] Example 3
> **Input:** `s = "2*(5+5*2)/3+(6/2+8)"`
> **Output:** `21`
> **Explanation:** `2*15/3 = 10`, `6/2+8 = 11`, `10 + 11 = 21`.

## Constraints

- `1 <= s.length <= 10^4`
- `s` contains digits, `+ - * / ( )` and spaces.
- No unary minus.

## Hints

> [!tip]- Hint 1
> Without parentheses, keep a running list of terms: push numbers after `+`/`-` (negated for `-`), and combine immediately with the last term after `*`/`/`. The answer is the sum of the list.

> [!tip]- Hint 2
> Handle parentheses with **recursion**: when you meet `(`, evaluate the inside with the same routine and treat its result as a number.

## Brute Force

> [!note]- Pseudo Code
> ```
> tokens = tokenize(s)                       // numbers and symbols
> while tokens contains '(':
>     find an innermost '(' ... ')' pair (no parentheses inside)
>     value = evalFlat(tokens between them)
>     replace '(' ... ')' with value
> return evalFlat(tokens)
>
> evalFlat(list):                             // two passes: * and /, then + and -
>     first pass: fold every '*' and '/' into its left neighbour
>     second pass: fold '+' and '-' left to right
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     struct Tok { bool num; long long v; char op; };
>     long long evalFlat(vector<Tok> t) {
>         vector<Tok> a{t[0]};
>         for (size_t i = 1; i < t.size(); i += 2) {        // fold * and /
>             char op = t[i].op; long long r = t[i + 1].v;
>             if (op == '*') a.back().v *= r;
>             else if (op == '/') a.back().v /= r;          // C++ truncates toward zero
>             else { a.push_back(t[i]); a.push_back(t[i + 1]); }
>         }
>         long long res = a[0].v;
>         for (size_t i = 1; i < a.size(); i += 2) res = a[i].op == '+' ? res + a[i + 1].v : res - a[i + 1].v;
>         return res;
>     }
> public:
>     int calculate(string s) {
>         vector<Tok> t;
>         for (size_t i = 0; i < s.size(); i++) {
>             if (s[i] == ' ') continue;
>             if (isdigit((unsigned char)s[i])) {
>                 long long v = 0;
>                 while (i < s.size() && isdigit((unsigned char)s[i])) v = v * 10 + (s[i++] - '0');
>                 i--; t.push_back({true, v, 0});
>             } else t.push_back({false, 0, s[i]});
>         }
>         while (true) {
>             int open = -1, close = -1;
>             for (int i = 0; i < (int)t.size(); i++) {
>                 if (!t[i].num && t[i].op == '(') open = i;
>                 if (!t[i].num && t[i].op == ')') { close = i; break; }  // innermost pair
>             }
>             if (close == -1) break;
>             long long v = evalFlat(vector<Tok>(t.begin() + open + 1, t.begin() + close));
>             t.erase(t.begin() + open, t.begin() + close + 1);    // O(n) rebuild each time
>             t.insert(t.begin() + open, {true, v, 0});
>         }
>         return (int)evalFlat(t);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> i = 0
> parse():                        // evaluates until ')' or end
>     terms = [], num = 0, op = '+'
>     while i < n:
>         c = s[i++]
>         if c is a digit: num = num * 10 + digit
>         if c == '(': num = parse()
>         if c is an operator or ')' or end of string:
>             apply op to num: '+' push num, '-' push -num,
>                              '*' terms.last *= num, '/' terms.last /= num
>             op = c, num = 0
>             if c == ')': break
>     return sum(terms)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     size_t i = 0;
>     long long parse(const string& s) {
>         vector<long long> terms;
>         long long num = 0;
>         char op = '+';
>         while (i <= s.size()) {
>             char c = i < s.size() ? s[i] : '\0';
>             i++;
>             if (c == ' ') continue;
>             if (isdigit((unsigned char)c)) { num = num * 10 + (c - '0'); continue; }
>             if (c == '(') { num = parse(s); continue; }      // sub-expression is just a number
>             if (op == '+') terms.push_back(num);
>             else if (op == '-') terms.push_back(-num);
>             else if (op == '*') terms.back() *= num;
>             else terms.back() /= num;
>             if (c == ')' || c == '\0') break;
>             op = c; num = 0;
>         }
>         long long sum = 0;
>         for (long long x : terms) sum += x;
>         return sum;
>     }
> public:
>     int calculate(string s) { i = 0; return (int)parse(s); }
> };
> ```

---
[[269-maximum-vacation-days|← Prev]] · [[00-index|All Problems]] · [[271-shortest-superstring-ii|Next →]]
