---
number: 230
title: "BST Iterator"
difficulty: Core
topics: [Binary Search Trees, Design, Stack & Queues]
tags: [dsa, binary-search-trees, design, stack-queues]
status: todo
---
# BST Iterator

<span class="badge core">Core</span> <span class="badge topic">Binary Search Trees</span> <span class="badge topic">Design</span> <span class="badge topic">Stack & Queues</span>

> [!abstract] Problem
> Implement a `BSTIterator` over a binary search tree that returns its values in **ascending (inorder)** order:
> - `BSTIterator(root)`: create the iterator.
> - `next()`: return the next smallest value.
> - `hasNext()`: return `true` if there is a next value.
>
> `next()` is only called when `hasNext()` is `true`. Aim for **O(1) average** time per call and **O(h)** memory.

## Examples

> [!example] Example 1
> **Input:** `root = [7, 3, 15, null, null, 9, 20]`; `next()`, `next()`, `hasNext()`, `next()`, `hasNext()`, `next()`, `next()`, `hasNext()`
> **Output:** `3, 7, true, 9, true, 15, 20, false`
> ![[tree-5cb4881d.svg]]

> [!example] Example 2
> **Input:** `root = [1]`; `hasNext()`, `next()`, `hasNext()`
> **Output:** `true, 1, false`

> [!example] Example 3
> **Input:** `root = [2, 1, 3]`; `next()`, `next()`, `next()`, `hasNext()`
> **Output:** `1, 2, 3, false`

## Constraints

- `1 <= number of nodes <= 10^5`
- `0 <= Node.val <= 10^6`
- At most `10^5` calls to `next` and `hasNext`.

## Hints

> [!tip]- Hint 1
> The simplest version does the whole inorder traversal up front into an array and walks an index, using O(n) memory.

> [!tip]- Hint 2
> Simulate the inorder traversal lazily with a **stack**: push the leftmost path. `next()` pops a node, then pushes the leftmost path of its right child. Each node is pushed and popped once, so the average cost is O(1).

## Brute Force

> [!note]- Pseudo Code
> ```
> constructor: values = inorder traversal of the tree; i = 0
> next():    return values[i++]
> hasNext(): return i < len(values)
> ```

> [!info] Complexity
> **Time:** `O(n) to build, O(1) per call` · **Space:** `O(n)`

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
> class BSTIterator {
>     vector<int> vals;
>     size_t i = 0;
>     void inorder(TreeNode* n) {
>         if (!n) return;
>         inorder(n->left);
>         vals.push_back(n->val);
>         inorder(n->right);
>     }
> public:
>     BSTIterator(TreeNode* root) { inorder(root); }  // everything up front
>     int next() { return vals[i++]; }
>     bool hasNext() { return i < vals.size(); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> constructor: pushLeft(root)
> pushLeft(n): while n: stack.push(n); n = n.left
> next():
>     node = stack.pop()
>     pushLeft(node.right)
>     return node.val
> hasNext(): return stack not empty
> ```

> [!info] Complexity
> **Time:** `O(1) amortized per call` · **Space:** `O(h)`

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
> class BSTIterator {
>     stack<TreeNode*> st;  // path of nodes still to visit
>     void pushLeft(TreeNode* n) {
>         for (; n; n = n->left) st.push(n);
>     }
> public:
>     BSTIterator(TreeNode* root) { pushLeft(root); }
>     int next() {
>         TreeNode* n = st.top(); st.pop();
>         pushLeft(n->right);  // the next values come from the right subtree
>         return n->val;
>     }
>     bool hasNext() { return !st.empty(); }
> };
> ```

---
[[229-maximum-of-minimums-for-every-window-size|← Prev]] · [[00-index|All Problems]] · [[231-find-median-in-a-stream|Next →]]
