---
number: 206
title: "Floor and Ceil in a BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Floor and Ceil in a BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and an integer `key`, return `[floor, ceil]`:
> - **floor**: the largest value in the tree that is `<= key`.
> - **ceil**: the smallest value in the tree that is `>= key`.
> - Use `-1` when the floor or ceil doesn't exist.

## Examples

> [!example] Example 1
> **Input:** `root = [8, 4, 12, 2, 6, 10, 14]`, `key = 11`
> **Output:** `[10, 12]`
> ![[tree-ae4fb4c2.svg]]

> [!example] Example 2
> **Input:** `root = [8, 4, 12, 2, 6, 10, 14]`, `key = 6`
> **Output:** `[6, 6]`
> **Explanation:** The key itself is in the tree.

> [!example] Example 3
> **Input:** `root = [8, 4, 12, 2, 6, 10, 14]`, `key = 1`
> **Output:** `[-1, 2]`
> **Explanation:** Nothing is `<= 1`.

## Constraints

- `1 <= number of nodes <= 10^5`
- `1 <= Node.val, key <= 10^9`
- All values are unique.

## Hints

> [!tip]- Hint 1
> Visiting every node and tracking the best candidates works, but ignores the BST ordering.

> [!tip]- Hint 2
> Walk down from the root. If `node.val <= key`, it's a floor candidate and anything better is to the **right**. If `node.val >= key`, it's a ceil candidate and anything better is to the **left**.

## Brute Force

> [!note]- Pseudo Code
> ```
> floor = -1, ceil = -1
> for every node (any traversal):
>     if node.val <= key: floor = max(floor, node.val)
>     if node.val >= key: ceil = (ceil == -1) ? node.val : min(ceil, node.val)
> return [floor, ceil]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(h) recursion`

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
>     void visit(TreeNode* n, int key, int& fl, int& ce) {
>         if (!n) return;
>         if (n->val <= key) fl = max(fl, n->val);
>         if (n->val >= key) ce = (ce == -1) ? n->val : min(ce, n->val);
>         visit(n->left, key, fl, ce);   // checks every node
>         visit(n->right, key, fl, ce);
>     }
> public:
>     vector<int> floorCeil(TreeNode* root, int key) {
>         int fl = -1, ce = -1;
>         visit(root, key, fl, ce);
>         return {fl, ce};
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> floor = -1, node = root
> while node:
>     if node.val == key: floor = key; break
>     if node.val < key: floor = node.val, node = node.right
>     else: node = node.left
> ceil = -1, node = root
> while node:
>     if node.val == key: ceil = key; break
>     if node.val > key: ceil = node.val, node = node.left
>     else: node = node.right
> return [floor, ceil]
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
>     vector<int> floorCeil(TreeNode* root, int key) {
>         int fl = -1, ce = -1;
>         for (TreeNode* n = root; n; ) {
>             if (n->val == key) { fl = key; break; }
>             if (n->val < key) { fl = n->val; n = n->right; }  // candidate; look for a bigger one
>             else n = n->left;
>         }
>         for (TreeNode* n = root; n; ) {
>             if (n->val == key) { ce = key; break; }
>             if (n->val > key) { ce = n->val; n = n->left; }   // candidate; look for a smaller one
>             else n = n->right;
>         }
>         return {fl, ce};
>     }
> };
> ```

---
[[205-merge-k-sorted-arrays|← Prev]] · [[00-index|All Problems]] · [[207-maximum-xor-of-two-numbers-in-an-array|Next →]]
