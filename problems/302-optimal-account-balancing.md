---
number: 302
title: "Optimal Account Balancing"
difficulty: Pro
topics: [Recursion & Backtracking, Bit Manipulation, Dynamic Programming]
tags: [dsa, recursion-backtracking, bit-manipulation, dynamic-programming]
status: todo
---
# Optimal Account Balancing

<span class="badge pro">Pro</span> <span class="badge topic">Recursion & Backtracking</span> <span class="badge topic">Bit Manipulation</span> <span class="badge topic">Dynamic Programming</span>

> [!abstract] Problem
> A list of `transactions` is given, where `transactions[i] = [from, to, amount]` means person `from` gave `amount` to person `to`. Return the **minimum number of transactions** needed to settle all debts.

## Examples

> [!example] Example 1
> **Input:** `transactions = [[0,1,10], [2,0,5]]`
> **Output:** `2`
> **Explanation:** Person 1 pays 5 to person 0 and 5 to person 2.

> [!example] Example 2
> **Input:** `transactions = [[0,1,10], [1,0,1], [1,2,5], [2,0,5]]`
> **Output:** `1`
> **Explanation:** Person 1 pays 4 to person 0; everyone else is already even.

> [!example] Example 3
> **Input:** `transactions = [[0,1,5], [1,0,5]]`
> **Output:** `0`
> **Explanation:** The two transfers cancel out.

## Constraints

- `1 <= transactions.length <= 8`
- `0 <= from, to < 12`, `from != to`
- `1 <= amount <= 100`

## Hints

> [!tip]- Hint 1
> Only each person's **net balance** matters. Drop people with balance 0; the rest must be settled.

> [!tip]- Hint 2
> A group of people whose balances sum to 0 can be settled with `size − 1` transfers. So the answer is `k − (maximum number of disjoint zero-sum groups)`, where `k` is the number of non-zero balances. Find that maximum with a **bitmask DP** over subsets.

## Brute Force

> [!note]- Pseudo Code
> ```
> debts = list of non-zero net balances
> settle(i):
>     skip i while debts[i] == 0
>     if i == len(debts): return 0
>     best = infinity
>     for j in i+1 .. end with debts[j] of opposite sign:
>         debts[j] += debts[i]                 // i settles fully with j
>         best = min(best, 1 + settle(i + 1))
>         debts[j] -= debts[i]
>     return best
> ```

> [!info] Complexity
> **Time:** `O(k!)` · **Space:** `O(k) recursion`

> [!warning]- C++ Code
> ```cpp
> class Solution {
>     vector<int> debts;
>     int settle(int i) {
>         while (i < (int)debts.size() && debts[i] == 0) i++;
>         if (i == (int)debts.size()) return 0;
>         int best = INT_MAX;
>         for (int j = i + 1; j < (int)debts.size(); j++)
>             if ((long long)debts[i] * debts[j] < 0) {
>                 debts[j] += debts[i];  // i is cleared by paying j
>                 best = min(best, 1 + settle(i + 1));
>                 debts[j] -= debts[i];
>             }
>         return best;
>     }
> public:
>     int minTransfers(vector<vector<int>>& transactions) {
>         map<int, int> bal;
>         for (auto& t : transactions) { bal[t[0]] -= t[2]; bal[t[1]] += t[2]; }
>         debts.clear();
>         for (auto& [p, b] : bal) if (b != 0) debts.push_back(b);
>         return settle(0);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> debts = non-zero net balances, k = len(debts)
> sum[mask] = total balance of people in mask
> dp[mask] = most zero-sum groups the people in mask can be split into
> for mask in 1 .. 2^k - 1:
>     for each person i in mask:
>         dp[mask] = max(dp[mask], dp[mask without i])
>     if sum[mask] == 0: dp[mask] += 1
> return k - dp[full mask]
> ```

> [!info] Complexity
> **Time:** `O(2^k · k)` · **Space:** `O(2^k)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int minTransfers(vector<vector<int>>& transactions) {
>         map<int, int> bal;
>         for (auto& t : transactions) { bal[t[0]] -= t[2]; bal[t[1]] += t[2]; }
>         vector<int> debts;
>         for (auto& [p, b] : bal) if (b != 0) debts.push_back(b);
>         int k = debts.size(), full = (1 << k) - 1;
>         vector<int> sum(1 << k, 0), dp(1 << k, 0);
>         for (int mask = 1; mask <= full; mask++) {
>             int low = __builtin_ctz(mask);
>             sum[mask] = sum[mask & (mask - 1)] + debts[low];
>             for (int i = 0; i < k; i++)
>                 if (mask >> i & 1) dp[mask] = max(dp[mask], dp[mask ^ (1 << i)]);
>             if (sum[mask] == 0) dp[mask]++;  // mask closes another zero-sum group
>         }
>         return k - dp[full];
>     }
> };
> ```

---
[[301-boundary-of-binary-tree|← Prev]] · [[00-index|All Problems]] · [[303-sort-characters-by-frequency|Next →]]
