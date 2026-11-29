---
number: 103
title: "Delete a Node in BST"
difficulty: Core
topics: [Binary Search Trees]
tags: [dsa, binary-search-trees]
status: todo
---
# Delete a Node in BST

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span>

> [!abstract] Problem
> Given the `root` of a binary search tree and a `key`, delete the node with value `key` (if it exists) and return the root of the resulting tree, which must **still be a valid BST**.
> - Any valid BST containing the remaining values is accepted.

## Examples

> [!example] Example 1
> **Input:** `root = [5, 3, 6, 2, 4, null, 7]`, `key = 3`
> **Output:** `[5, 4, 6, 2, null, null, 7]`
> **Explanation:** `3` is replaced by its inorder successor `4`.
> ![[tree-846509f3.svg]]

> [!example] Example 2
> **Input:** `root = [5, 3, 6, 2, 4, null, 7]`, `key = 0`
> **Output:** `[5, 3, 6, 2, 4, null, 7]`
> **Explanation:** `0` isn't in the tree, so nothing changes.

> [!example] Example 3
> **Input:** `root = []`, `key = 0`
> **Output:** `[]`
> **Explanation:** Empty tree.

## Constraints

- `0 <= number of nodes <= 10^4`
- `-10^5 <= Node.val, key <= 10^5`
- All values are unique; `root` is a valid BST.

## Hints

> [!tip]- Hint 1
> An inorder traversal of a BST is sorted. Removing the key from that sorted list and rebuilding a balanced BST is correct, but it touches every node.

> [!tip]- Hint 2
> Search down one path. When you find the node: with zero or one child, return that child; with two children, copy in the **inorder successor** (leftmost node of the right subtree) and delete the successor from the right subtree.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = inorder traversal of root (sorted)
> remove key from vals if present
> return build(vals, 0, len - 1)
>
> build(vals, lo, hi):            // balanced BST from a sorted range
>     if lo > hi: return null
>     mid = (lo + hi) / 2
>     node = new node(vals[mid])
>     node.left = build(vals, lo, mid - 1); node.right = build(vals, mid + 1, hi)
>     return node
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
>     void collect(TreeNode* r, vector<int>& v) { if (!r) return; collect(r->left, v); v.push_back(r->val); collect(r->right, v); }
>     TreeNode* buildBalanced(const vector<int>& v, int lo, int hi) {
>         if (lo > hi) return nullptr;
>         int mid = (lo + hi) / 2;
>         TreeNode* node = new TreeNode(v[mid]);
>         node->left = buildBalanced(v, lo, mid - 1);
>         node->right = buildBalanced(v, mid + 1, hi);
>         return node;
>     }
> public:
>     TreeNode* deleteNode(TreeNode* root, int key) {
>         vector<int> vals;
>         collect(root, vals);  // sorted, because it's a BST
>         vals.erase(remove(vals.begin(), vals.end(), key), vals.end());
>         return buildBalanced(vals, 0, (int)vals.size() - 1);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> deleteNode(node, key):
>     if node is null: return null
>     if key < node.val: node.left = deleteNode(node.left, key)
>     else if key > node.val: node.right = deleteNode(node.right, key)
>     else:
>         if node.left is null: return node.right
>         if node.right is null: return node.left
>         succ = leftmost node of node.right
>         node.val = succ.val
>         node.right = deleteNode(node.right, succ.val)
>     return node
> ```

> [!info] Complexity
> **Time:** `O(h)` · **Space:** `O(h) recursion`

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
>     TreeNode* deleteNode(TreeNode* root, int key) {
>         if (!root) return nullptr;
>         if (key < root->val) root->left = deleteNode(root->left, key);
>         else if (key > root->val) root->right = deleteNode(root->right, key);
>         else {
>             if (!root->left) return root->right;   // 0 or 1 child: splice it out
>             if (!root->right) return root->left;
>             TreeNode* succ = root->right;
>             while (succ->left) succ = succ->left;  // inorder successor
>             root->val = succ->val;
>             root->right = deleteNode(root->right, succ->val);
>         }
>         return root;
>     }
> };
> ```

---
[[102-next-greater-element|← Prev]] · [[00-index|All Problems]] · [[104-assign-cookies|Next →]]
