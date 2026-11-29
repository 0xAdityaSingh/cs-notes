---
number: 115
title: "Maximum XOR With an Element From an Array"
difficulty: Pro
topics: [Tries, Bit Manipulation]
tags: [dsa, tries, bit-manipulation]
status: todo
---
# Maximum XOR With an Element From an Array

<span class="badge pro">Pro</span> <span class="badge topic">Tries</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> You're given an array `nums` of non-negative integers and `queries[i] = [x, m]`. For each query, find the maximum of `x XOR nums[j]` over all `nums[j] <= m`. If no element is `<= m`, the answer is `-1`.
>
> Return the answers in query order.

## Examples

> [!example] Example 1
> **Input:** `nums = [0, 1, 2, 3, 4]`, `queries = [[3, 1], [1, 3], [5, 6]]`
> **Output:** `[3, 3, 7]`
> **Explanation:** `3 XOR 0 = 3`; `1 XOR 2 = 3`; `5 XOR 2 = 7`.

> [!example] Example 2
> **Input:** `nums = [5, 2, 4, 6, 6, 3]`, `queries = [[12, 4], [8, 1], [6, 3]]`
> **Output:** `[15, -1, 5]`
> **Explanation:** No element is `<= 1`, so the second answer is `-1`.

> [!example] Example 3
> **Input:** `nums = [1]`, `queries = [[1, 0]]`
> **Output:** `[-1]`

## Constraints

- `1 <= nums.length, queries.length <= 10^5`
- `0 <= nums[j], x, m <= 10^9`

## Hints

> [!tip]- Hint 1
> Checking every element for every query is O(n · q). The `<= m` limit is what makes a plain trie awkward.

> [!tip]- Hint 2
> Answer queries **offline**: sort `nums` and sort queries by `m`. Before each query, insert every number `<= m` into a binary **trie**, then walk the trie greedily choosing the opposite bit of `x` at each level.

## Brute Force

> [!note]- Pseudo Code
> ```
> for each query (x, m):
>     best = -1
>     for v in nums:
>         if v <= m: best = max(best, x XOR v)
>     answer.append(best)
> ```

> [!info] Complexity
> **Time:** `O(n · q)` · **Space:** `O(1) extra`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> maximizeXor(vector<int>& nums, vector<vector<int>>& queries) {
>         vector<int> ans;
>         for (auto& q : queries) {
>             int best = -1;
>             for (int v : nums)
>                 if (v <= q[1]) best = max(best, q[0] ^ v);
>             ans.push_back(best);
>         }
>         return ans;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort nums; sort query indices by m
> trie = empty, j = 0
> for each query (x, m, idx) in increasing m:
>     while j < n and nums[j] <= m: insert nums[j] into trie; j += 1
>     if trie empty: ans[idx] = -1; continue
>     walk 31 bits from high to low, preferring the child opposite to x's bit
>     ans[idx] = accumulated XOR
> ```

> [!info] Complexity
> **Time:** `O((n + q) · 31 + n log n + q log q)` · **Space:** `O(n · 31) trie`

> [!success]- C++ Code
> ```cpp
> class Solution {
>     struct TrieNode { int child[2] = {-1, -1}; };
>     vector<TrieNode> trie = {TrieNode()};
>     void insert(int v) {
>         int cur = 0;
>         for (int b = 30; b >= 0; b--) {
>             int bit = v >> b & 1;
>             if (trie[cur].child[bit] == -1) { trie[cur].child[bit] = trie.size(); trie.push_back(TrieNode()); }
>             cur = trie[cur].child[bit];
>         }
>     }
>     int best(int x) {
>         int cur = 0, res = 0;
>         for (int b = 30; b >= 0; b--) {
>             int want = (x >> b & 1) ^ 1;  // the opposite bit maximises XOR
>             if (trie[cur].child[want] != -1) { res |= 1 << b; cur = trie[cur].child[want]; }
>             else cur = trie[cur].child[want ^ 1];
>         }
>         return res;
>     }
> public:
>     vector<int> maximizeXor(vector<int>& nums, vector<vector<int>>& queries) {
>         sort(nums.begin(), nums.end());
>         vector<int> order(queries.size()), ans(queries.size());
>         iota(order.begin(), order.end(), 0);
>         sort(order.begin(), order.end(), [&](int a, int b) { return queries[a][1] < queries[b][1]; });
>         size_t j = 0;
>         for (int i : order) {
>             while (j < nums.size() && nums[j] <= queries[i][1]) insert(nums[j++]);
>             ans[i] = j == 0 ? -1 : best(queries[i][0]);
>         }
>         return ans;
>     }
> };
> ```

---
[[114-maximum-sum-of-non-adjacent-elements|← Prev]] · [[00-index|All Problems]] · [[116-find-missing-number|Next →]]
