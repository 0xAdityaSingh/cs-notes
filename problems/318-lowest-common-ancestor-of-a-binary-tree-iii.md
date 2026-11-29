---
number: 318
title: "Lowest Common Ancestor of a Binary Tree III"
difficulty: Core
topics: [Binary Trees, Two Pointers]
tags: [dsa, binary-trees, two-pointers]
status: todo
---
# Lowest Common Ancestor of a Binary Tree III

<span class="badge core">Core</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Each node of a binary tree has a pointer to its **parent** (the root's parent is `null`). You're given two nodes `p` and `q` of the same tree, but **not** the root. Return their **lowest common ancestor**: the deepest node that has both `p` and `q` as descendants (a node counts as its own descendant).
>
> ```cpp
> struct PNode { int val; PNode *left, *right, *parent; };
> ```

## Examples

> [!example] Example 1
> **Input:** `root = [3,5,1,6,2,0,8,null,null,7,4]`, `p = 5`, `q = 1`
> **Output:** `3`
> ![[tree-b3623f45.svg]]

> [!example] Example 2
> **Input:** same tree, `p = 5`, `q = 4`
> **Output:** `5`
> **Explanation:** 5 is an ancestor of 4, and a node is its own descendant.

> [!example] Example 3
> **Input:** `root = [1,2]`, `p = 1`, `q = 2`
> **Output:** `1`

## Constraints

- `2 <= number of nodes <= 10^5`
- All values are unique.
- `p != q`, and both exist in the tree.

## Hints

> [!tip]- Hint 1
> Following parent pointers from `p` gives its whole ancestor chain. The LCA is the first node on `q`'s chain that's also on `p`'s.

> [!tip]- Hint 2
> For O(1) space, treat the two upward paths like two linked lists that merge: walk both pointers up, and when one reaches `null` restart it at the **other** node. They meet at the LCA after at most `depth(p) + depth(q)` steps.

## Brute Force

> [!note]- Pseudo Code
> ```
> for a in ancestors of p (starting with p itself, going up):
>     for b in ancestors of q (starting with q):
>         if a == b: return a
> ```

> [!info] Complexity
> **Time:** `O(h²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> /*
> class Node {
> public:
>     int val;
>     vector<Node*> neighbors;
>     Node(int v) : val(v) {}
> };
> */
> struct PNode { int val; PNode *left = nullptr, *right = nullptr, *parent = nullptr; PNode(int v) : val(v) {} };
>
> class Solution {
> public:
>     PNode* lowestCommonAncestor(PNode* p, PNode* q) {
>         for (PNode* a = p; a; a = a->parent)        // each ancestor of p, deepest first
>             for (PNode* b = q; b; b = b->parent)    // compare with every ancestor of q
>                 if (a == b) return a;
>         return nullptr;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> a = p, b = q
> while a != b:
>     a = a.parent if a else q
>     b = b.parent if b else p
> return a
> ```

> [!info] Complexity
> **Time:** `O(h)` · **Space:** `O(1)`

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
> struct PNode { int val; PNode *left = nullptr, *right = nullptr, *parent = nullptr; PNode(int v) : val(v) {} };
>
> class Solution {
> public:
>     PNode* lowestCommonAncestor(PNode* p, PNode* q) {
>         PNode *a = p, *b = q;
>         while (a != b) {  // both walk depth(p) + depth(q) steps in total, then meet
>             a = a ? a->parent : q;
>             b = b ? b->parent : p;
>         }
>         return a;
>     }
> };
> ```

---
[[317-distance-of-nearest-cell-having-one|← Prev]] · [[00-index|All Problems]] · [[319-partition-to-k-equal-sum-subsets|Next →]]
