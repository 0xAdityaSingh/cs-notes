---
number: 45
title: "Construct a BT from Preorder and Inorder"
difficulty: Core
topics: [Binary Trees]
tags: [dsa, binary-trees]
status: todo
---
# Construct a BT from Preorder and Inorder

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span>

> [!abstract] Problem
> Given the `preorder` and `inorder` traversals of a binary tree with **unique** values, build the tree and return its `root`.

## Examples

> [!example] Example 1
> **Input:** `preorder = [3, 9, 20, 15, 7]`, `inorder = [9, 3, 15, 20, 7]`
> **Output:** `[3, 9, 20, null, null, 15, 7]`
> ![[tree-e9e54cc1.svg]]

> [!example] Example 2
> **Input:** `preorder = [1, 2]`, `inorder = [2, 1]`
> **Output:** `[1, 2]`
> **Explanation:** 2 is the left child of 1.

> [!example] Example 3
> **Input:** `preorder = [-1]`, `inorder = [-1]`
> **Output:** `[-1]`

## Constraints

- `1 <= n <= 3000`
- `-3000 <= values <= 3000`
- All values are unique and the traversals are of the same tree.

## Hints

> [!tip]- Hint 1
> The first preorder value is the root. Its position in `inorder` splits inorder into the left and right subtrees.

> [!tip]- Hint 2
> Searching for that position each time is O(n). Precompute a **value → inorder index** hash map, and walk preorder with a single moving index.

## Brute Force

> [!note]- Pseudo Code
> ```
> build(preL, preR, inL, inR):
>     if preL > preR: return null
>     root = new node(preorder[preL])
>     k = linear search for root.val in inorder[inL..inR]
>     leftSize = k - inL
>     root.left  = build(preL + 1, preL + leftSize, inL, k - 1)
>     root.right = build(preL + leftSize + 1, preR, k + 1, inR)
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
>     TreeNode* build(vector<int>& pre, int preL, int preR, vector<int>& in, int inL, int inR) {
>         if (preL > preR) return nullptr;
>         TreeNode* root = new TreeNode(pre[preL]);
>         int k = inL;
>         while (in[k] != pre[preL]) k++;  // linear search for the root
>         int leftSize = k - inL;
>         root->left = build(pre, preL + 1, preL + leftSize, in, inL, k - 1);
>         root->right = build(pre, preL + leftSize + 1, preR, in, k + 1, inR);
>         return root;
>     }
> public:
>     TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
>         return build(preorder, 0, preorder.size() - 1, inorder, 0, inorder.size() - 1);
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> pos = hash map value -> index in inorder
> pre = 0
> build(inL, inR):
>     if inL > inR: return null
>     root = new node(preorder[pre]); pre += 1
>     k = pos[root.val]
>     root.left  = build(inL, k - 1)
>     root.right = build(k + 1, inR)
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
>     int pre = 0;
>     TreeNode* build(vector<int>& preorder, int inL, int inR) {
>         if (inL > inR) return nullptr;
>         TreeNode* root = new TreeNode(preorder[pre++]);
>         int k = pos[root->val];
>         root->left = build(preorder, inL, k - 1);  // left first: matches preorder order
>         root->right = build(preorder, k + 1, inR);
>         return root;
>     }
> public:
>     TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
>         for (int i = 0; i < (int)inorder.size(); i++) pos[inorder[i]] = i;
>         return build(preorder, 0, inorder.size() - 1);
>     }
> };
> ```

---
[[044-trie-implementation-and-advanced-operations|← Prev]] · [[00-index|All Problems]] · [[046-search-in-rotated-sorted-array-i|Next →]]
