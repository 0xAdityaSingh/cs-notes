---
number: 177
title: "Inorder Successor and Predecessor in BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Inorder Successor and Predecessor in BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a BST and a value `key` (which may or may not be in the tree), return `[predecessor, successor]`:
> - **predecessor**: the largest value in the tree that is **smaller** than `key`.
> - **successor**: the smallest value in the tree that is **greater** than `key`.
>
> Use `-1` when one doesn't exist.

## Examples

> [!example] Example 1
> **Input:** `root = [50, 30, 70, 20, 40, 60, 80]`, `key = 65`
> **Output:** `[60, 70]`
> **Explanation:** 65 isn't in the tree; 60 is just below, 70 just above.
> ![[tree-8f890e16.svg]]

> [!example] Example 2
> **Input:** `root = [50, 30, 70, 20, 40, 60, 80]`, `key = 40`
> **Output:** `[30, 50]`

> [!example] Example 3
> **Input:** `root = [8, 1, 9, null, 4, null, 10, 3]`, `key = 10`
> **Output:** `[9, -1]`
> **Explanation:** 10 is the largest value, so there is no successor.

## Constraints

- `1 <= number of nodes <= 10^5`
- `1 <= Node.val, key <= 10^5`
- All values are distinct.

## Hints

> [!tip]- Hint 1
> An inorder traversal lists the BST in sorted order; the answer is the neighbours of `key` in that list.

> [!tip]- Hint 2
> Walk down from the root once: whenever you go **left** (key < node), that node is a successor candidate; whenever you go **right** (key > node), it's a predecessor candidate. At an equal node, look into both subtrees' extremes, or simply continue both walks.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = inorder traversal (sorted)
> pred = largest v in vals with v < key, else -1
> succ = smallest v in vals with v > key, else -1
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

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
>     void inorder(TreeNode* n, vector<int>& out) {
>         if (!n) return;
>         inorder(n->left, out); out.push_back(n->val); inorder(n->right, out);
>     }
> public:
>     vector<int> succPredBST(TreeNode* root, int key) {
>         vector<int> vals;
>         inorder(root, vals);  // sorted, because it's a BST
>         int pred = -1, succ = -1;
>         for (int v : vals) {
>             if (v < key) pred = v;
>             else if (v > key) { succ = v; break; }
>         }
>         return {pred, succ};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> pred = -1, succ = -1
> node = root
> while node: if node.val < key: pred = node.val; node = node.right
>             else: node = node.left           // node.val >= key
> node = root
> while node: if node.val > key: succ = node.val; node = node.left
>             else: node = node.right          // node.val <= key
> return [pred, succ]
> ```

> [!info] Complexity
> **Time:** `O(h)` · **Space:** `O(1)`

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
> public:
>     vector<int> succPredBST(TreeNode* root, int key) {
>         int pred = -1, succ = -1;
>         for (TreeNode* n = root; n;) {
>             if (n->val < key) { pred = n->val; n = n->right; }  // candidate; look for a bigger one
>             else n = n->left;
>         }
>         for (TreeNode* n = root; n;) {
>             if (n->val > key) { succ = n->val; n = n->left; }   // candidate; look for a smaller one
>             else n = n->right;
>         }
>         return {pred, succ};
>     }
> };
> ```

---
[[176-sort-a-stack|← Prev]] · [[00-index|All Problems]] · [[178-longest-subarray-with-sum-k|Next →]]
