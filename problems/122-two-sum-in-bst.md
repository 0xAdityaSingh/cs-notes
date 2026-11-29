---
number: 122
title: "Two Sum in BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Two Sum in BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and an integer `k`, return `true` if there are **two different nodes** whose values sum to `k`.

## Examples

> [!example] Example 1
> **Input:** `root = [5, 3, 6, 2, 4, null, 7]`, `k = 9`
> **Output:** `true`
> **Explanation:** `2 + 7`, `3 + 6` and `4 + 5` all work.
> ![[tree-846509f3.svg]]

> [!example] Example 2
> **Input:** `root = [5, 3, 6, 2, 4, null, 7]`, `k = 28`
> **Output:** `false`

> [!example] Example 3
> **Input:** `root = [1]`, `k = 2`
> **Output:** `false`
> **Explanation:** The same node can't be used twice.

## Constraints

- `1 <= number of nodes <= 10^4`
- `-10^4 <= Node.val <= 10^4`
- `-10^5 <= k <= 10^5`

## Hints

> [!tip]- Hint 1
> For each node you could search the BST for `k - node.val`, but that's O(n · h) and you must avoid pairing a node with itself.

> [!tip]- Hint 2
> An inorder traversal is sorted, so the two-pointer trick applies. Instead of building the array, use two **BST iterators**: one ascending (smallest first), one descending (largest first), each with an O(h) stack.

## Brute Force

> [!note]- Pseudo Code
> ```
> for every node a (any traversal):
>     b = BST search for k - a.val
>     if b exists and b != a: return true
> return false
> ```

> [!info] Complexity
> **Time:** `O(n · h)` · **Space:** `O(h) recursion`

> [!warning]- C++ Code
> ```cpp
> /*
> struct TreeNode {
>     int val;
>     TreeNode* left;
>     TreeNode* right;
>     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
> };
> */
> class Solution {
>     TreeNode* find(TreeNode* r, int v) {
>         while (r && r->val != v) r = v < r->val ? r->left : r->right;
>         return r;
>     }
>     bool visit(TreeNode* node, TreeNode* root, int k) {
>         if (!node) return false;
>         TreeNode* other = find(root, k - node->val);  // fresh search for every node
>         if (other && other != node) return true;
>         return visit(node->left, root, k) || visit(node->right, root, k);
>     }
> public:
>     bool findTarget(TreeNode* root, int k) { return visit(root, root, k); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> lo = ascending iterator (push left spine), hi = descending iterator (push right spine)
> i = lo.next(), j = hi.next()
> while i != j (different nodes, i.val < j.val):
>     if i.val + j.val == k: return true
>     if sum < k: i = lo.next() else: j = hi.next()
> return false
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h)`

> [!success]- C++ Code
> ```cpp
> /*
> struct TreeNode {
>     int val;
>     TreeNode* left;
>     TreeNode* right;
>     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
> };
> */
> class Solution {
>     struct It {  // BST iterator: forward = ascending, otherwise descending
>         stack<TreeNode*> st; bool fwd;
>         It(TreeNode* r, bool f) : fwd(f) { push(r); }
>         void push(TreeNode* n) { while (n) { st.push(n); n = fwd ? n->left : n->right; } }
>         TreeNode* next() {
>             TreeNode* n = st.top(); st.pop();
>             push(fwd ? n->right : n->left);
>             return n;
>         }
>     };
> public:
>     bool findTarget(TreeNode* root, int k) {
>         if (!root) return false;
>         It lo(root, true), hi(root, false);
>         TreeNode *i = lo.next(), *j = hi.next();
>         while (i != j && i->val < j->val) {
>             int sum = i->val + j->val;
>             if (sum == k) return true;
>             if (sum < k) i = lo.next();
>             else j = hi.next();
>         }
>         return false;
>     }
> };
> ```

---
[[121-kth-largest-element-in-a-stream-of-running-integers|← Prev]] · [[00-index|All Problems]] · [[123-minimum-time-taken-to-burn-the-bt-from-a-given-node|Next →]]
