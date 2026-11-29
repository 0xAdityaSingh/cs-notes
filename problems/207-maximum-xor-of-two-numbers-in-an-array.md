---
number: 207
title: "Maximum XOR of Two Numbers in an Array"
difficulty: Core
topics: [Tries, Bit Manipulation]
tags: [dsa, tries, bit-manipulation]
status: todo
---
# Maximum XOR of Two Numbers in an Array

<span class="badge core">Core</span> <span class="badge topic">Tries</span> <span class="badge topic">Bit Manipulation</span>

> [!abstract] Problem
> Given an array of non-negative integers `nums`, return the **maximum value of `nums[i] XOR nums[j]`** over all `0 <= i <= j < n`.

## Examples

> [!example] Example 1
> **Input:** `nums = [3, 10, 5, 25, 2, 8]`
> **Output:** `28`
> **Explanation:** `5 XOR 25 = 28`.

> [!example] Example 2
> **Input:** `nums = [14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]`
> **Output:** `127`

> [!example] Example 3
> **Input:** `nums = [0]`
> **Output:** `0`
> **Explanation:** Only `0 XOR 0`.

## Constraints

- `1 <= n <= 2 * 10^5`
- `0 <= nums[i] <= 2^31 - 1`

## Hints

> [!tip]- Hint 1
> XOR is maximised by making the **highest bits** differ. Checking all pairs is O(n²).

> [!tip]- Hint 2
> Insert every number into a **binary trie** of its 31 bits, highest first. For each number, walk the trie preferring the **opposite** bit at every level; each successful choice sets that bit in the XOR.

## Brute Force

> [!note]- Pseudo Code
> ```
> best = 0
> for i from 0 to n-1:
>     for j from i to n-1:
>         best = max(best, nums[i] XOR nums[j])
> return best
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int findMaximumXOR(vector<int>& nums) {
>         int best = 0;
>         for (size_t i = 0; i < nums.size(); i++)
>             for (size_t j = i; j < nums.size(); j++)  // every pair
>                 best = max(best, nums[i] ^ nums[j]);
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> trie with child[0] and child[1]
> insert every number bit by bit from bit 30 down to 0
> best = 0
> for x in nums:
>     node = root, cur = 0
>     for b from 30 down to 0:
>         bit = (x >> b) & 1
>         if node has child[1 - bit]: cur |= 1 << b, node = child[1 - bit]
>         else: node = child[bit]
>     best = max(best, cur)
> return best
> ```

> [!info] Complexity
> **Time:** `O(31 · n)` · **Space:** `O(31 · n) trie nodes`

> [!success]- C++ Code
> ```cpp
> /*
> class Node {
> public:
>     int val;
>     vector<Node*> neighbors;
>     Node(int v) : val(v) {}
> };
> */
> class Solution {
>     struct Node { Node* child[2] = {nullptr, nullptr}; };
> public:
>     int findMaximumXOR(vector<int>& nums) {
>         Node* root = new Node();
>         for (int x : nums) {
>             Node* n = root;
>             for (int b = 30; b >= 0; b--) {
>                 int bit = (x >> b) & 1;
>                 if (!n->child[bit]) n->child[bit] = new Node();
>                 n = n->child[bit];
>             }
>         }
>         int best = 0;
>         for (int x : nums) {
>             Node* n = root; int cur = 0;
>             for (int b = 30; b >= 0; b--) {
>                 int bit = (x >> b) & 1;
>                 if (n->child[1 - bit]) { cur |= 1 << b; n = n->child[1 - bit]; }  // opposite bit sets this XOR bit
>                 else n = n->child[bit];
>             }
>             best = max(best, cur);
>         }
>         return best;
>     }
> };
> ```

---
[[206-floor-and-ceil-in-a-bst|← Prev]] · [[00-index|All Problems]] · [[208-palindrome-partitioning-ii|Next →]]
