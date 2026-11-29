---
number: 221
title: "Construct a BT from Postorder and Inorder"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Construct a BT from Postorder and Inorder

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `inorder` and `postorder` traversals of a binary tree with **unique** values, build the tree and return its `root`.

## Examples

> [!example] Example 1
> **Input:** `inorder = [9, 3, 15, 20, 7]`, `postorder = [9, 15, 7, 20, 3]`
> **Output:** `[3, 9, 20, null, null, 15, 7]`
> **Explanation:** The last postorder value, 3, is the root.
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `inorder = [2, 1]`, `postorder = [2, 1]`
> **Output:** `[1, 2]`
> **Explanation:** 2 is the left child of 1.

> [!example] Example 3
> **Input:** `inorder = [-1]`, `postorder = [-1]`
> **Output:** `[-1]`

## Constraints

- `1 <= n <= 3000`
- `-3000 <= values <= 3000`
- All values are unique and both arrays describe the same tree.

## Hints

> [!tip]- Hint 1
> The **last** postorder value is the root. Its position in `inorder` splits the inorder array into the left and right subtrees.

> [!tip]- Hint 2
> Walk postorder **from the back** with one index. Because postorder is left, right, root, building the **right** subtree before the left consumes the values in the right order. Use a hash map for the inorder positions.

## Brute Force

> [!note]- Pseudo Code
> ```
> build(inL, inR, postL, postR):
>     if inL > inR: return null
>     root = new node(postorder[postR])
>     k = linear search for root.val in inorder[inL..inR]
>     leftSize = k - inL
>     root.left  = build(inL, k - 1, postL, postL + leftSize - 1)
>     root.right = build(k + 1, inR, postL + leftSize, postR - 1)
>     return root
> ```

> [!info] Complexity
> **Time:** `O(n²) worst case` · **Space:** `O(h) recursion`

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
>     TreeNode* build(vector<int>& in, int inL, int inR, vector<int>& post, int postL, int postR) {
>         if (inL > inR) return nullptr;
>         TreeNode* root = new TreeNode(post[postR]);
>         int k = inL;
>         while (in[k] != root->val) k++;  // linear search for the root
>         int leftSize = k - inL;
>         root->left = build(in, inL, k - 1, post, postL, postL + leftSize - 1);
>         root->right = build(in, k + 1, inR, post, postL + leftSize, postR - 1);
>         return root;
>     }
> public:
>     TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) {
>         int n = inorder.size();
>         return build(inorder, 0, n - 1, postorder, 0, n - 1);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> pos = hash map value -> index in inorder
> p = n - 1                         // walks postorder from the back
> build(inL, inR):
>     if inL > inR: return null
>     root = new node(postorder[p]); p -= 1
>     k = pos[root.val]
>     root.right = build(k + 1, inR)   // right first: postorder read backwards is root, right, left
>     root.left  = build(inL, k - 1)
>     return root
> return build(0, n - 1)
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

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
>     unordered_map<int, int> pos;  // value -> index in inorder
>     int p;
>     TreeNode* build(vector<int>& post, int inL, int inR) {
>         if (inL > inR) return nullptr;
>         TreeNode* root = new TreeNode(post[p--]);
>         int k = pos[root->val];
>         root->right = build(post, k + 1, inR);  // right before left
>         root->left = build(post, inL, k - 1);
>         return root;
>     }
> public:
>     TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) {
>         for (int i = 0; i < (int)inorder.size(); i++) pos[inorder[i]] = i;
>         p = (int)postorder.size() - 1;
>         return build(postorder, 0, (int)inorder.size() - 1);
>     }
> };
> ```

---
[[220-find-the-starting-point-in-ll|← Prev]] · [[00-index|All Problems]] · [[222-permutations-of-a-string|Next →]]
