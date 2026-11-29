---
number: 275
title: "Number of Beautiful Integers in the Range"
difficulty: Pro
topics: [Dynamic Programming, Mathematics]
tags: [dsa, dynamic-programming, mathematics]
status: todo
---
# Number of Beautiful Integers in the Range

<span class="badge pro">Pro</span> <span class="badge topic">Dynamic Programming</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> An integer is **beautiful** if:
> - it has the **same number of even and odd digits**, and
> - it is **divisible by `k`**.
>
> Given `low`, `high` and `k`, return how many beautiful integers lie in `[low, high]`.

## Examples

> [!example] Example 1
> **Input:** `low = 10`, `high = 20`, `k = 3`
> **Output:** `2`
> **Explanation:** 12 (one odd, one even digit, divisible by 3) and 18.

> [!example] Example 2
> **Input:** `low = 1`, `high = 10`, `k = 1`
> **Output:** `1`
> **Explanation:** Only 10 has one odd and one even digit.

> [!example] Example 3
> **Input:** `low = 5`, `high = 5`, `k = 2`
> **Output:** `0`
> **Explanation:** 5 has one odd digit and no even digit.

## Constraints

- `0 < low <= high <= 10^9`
- `0 < k <= 20`

## Hints

> [!tip]- Hint 1
> The range can hold a billion numbers, so count instead of enumerate: answer = `count(high) − count(low − 1)` where `count(x)` counts beautiful numbers in `[1, x]`.

> [!tip]- Hint 2
> **Digit DP** over the digits of `x`, tracking: position, `even − odd` difference, remainder mod `k`, whether you're still tight to `x`, and whether the number has started (leading zeros don't count as even digits).

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for x from low to high:
>     even = count of even digits of x
>     odd  = count of odd digits of x
>     if even == odd and x % k == 0: count += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O((high − low) · digits)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int numberOfBeautifulIntegers(int low, int high, int k) {
>         int count = 0;
>         for (long long x = low; x <= high; x++) {
>             int even = 0, odd = 0;
>             for (long long y = x; y > 0; y /= 10) (y % 10) % 2 ? odd++ : even++;
>             count += even == odd && x % k == 0;  // checks every number in the range
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count(x): number of beautiful integers in [1, x]
>     digits = decimal digits of x
>     dp(pos, diff, rem, tight, started):
>         if pos == len: return started and diff == 0 and rem == 0
>         limit = tight ? digits[pos] : 9
>         total = 0
>         for d from 0 to limit:
>             nowStarted = started or d != 0
>             nd = diff + (nowStarted ? (d even ? +1 : -1) : 0)
>             total += dp(pos + 1, nd, (rem * 10 + d) % k, tight and d == limit, nowStarted)
>         return total           // memoise on (pos, diff, rem) when not tight and started
> return count(high) - count(low - 1)
> ```

> [!info] Complexity
> **Time:** `O(digits · digits · k · 10)` · **Space:** `O(digits² · k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     string s; int k;
>     int memo[11][21][20][2][2];
>     int dp(int pos, int diff, int rem, bool tight, bool started) {
>         if (pos == (int)s.size()) return started && diff == 10 && rem == 0;  // diff stored with +10 offset
>         int& m = memo[pos][diff][rem][tight][started];
>         if (m != -1) return m;
>         int limit = tight ? s[pos] - '0' : 9, total = 0;
>         for (int d = 0; d <= limit; d++) {
>             bool st = started || d != 0;
>             int nd = diff + (st ? (d % 2 == 0 ? 1 : -1) : 0);
>             total += dp(pos + 1, nd, (rem * 10 + d) % k, tight && d == limit, st);
>         }
>         return m = total;
>     }
>     int count(int x) {
>         if (x <= 0) return 0;
>         s = to_string(x);
>         memset(memo, -1, sizeof memo);
>         return dp(0, 10, 0, true, false);
>     }
> public:
>     int numberOfBeautifulIntegers(int low, int high, int k) {
>         this->k = k;
>         return count(high) - count(low - 1);
>     }
> };
> ```

---
[[274-minimum-unique-word-abbreviation|← Prev]] · [[00-index|All Problems]] · [[276-ternary-expression-parser|Next →]]
