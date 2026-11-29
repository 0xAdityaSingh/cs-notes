---
number: 288
title: "Print All Nodes at a Distance of K in BT"
difficulty: Pro
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Print All Nodes at a Distance of K in BT

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> Given the `root` of a binary tree, a `target` node in it, and an integer `k`, return the values of all nodes at **distance exactly `k`** from `target`, in any order. Distance is the number of edges on the path between two nodes (the path may go up through parents).

## Examples

> [!example] Example 1
> **Input:** `root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4]`, `target = 5`, `k = 2`
> **Output:** `[7, 4, 1]`
> **Explanation:** 7 and 4 are two steps down from 5; 1 is up to 3 and then down.
> ![[tree-b3623f45.svg]]

> [!example] Example 2
> **Input:** same tree, `target = 5`, `k = 0`
> **Output:** `[5]`
> **Explanation:** Distance 0 is the target itself.

> [!example] Example 3
> **Input:** `root = [1]`, `target = 1`, `k = 3`
> **Output:** `[]`
> **Explanation:** No node is that far away.

## Constraints

- `1 <= number of nodes <= 500`
- All values are unique.
- `target` is a node in the tree.
- `0 <= k <= 1000`

## Hints

> [!tip]- Hint 1
> A tree only lets you walk down. If you knew each node's **parent**, the tree would be an undirected graph and you could walk in every direction from the target.

> [!tip]- Hint 2
> Record parents in one DFS, then run a **BFS from the target** over left, right and parent edges, stopping after k levels. Everything in the queue at that point is the answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> path(root, x): list of nodes from root down to x
> dist(a, b):
>     pa = path(root, a), pb = path(root, b)
>     common = length of the shared prefix of pa and pb
>     return (len(pa) - common) + (len(pb) - common)
> result = every node v with dist(v, target) == k
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(n)`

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
>     bool path(TreeNode* r, TreeNode* x, vector<TreeNode*>& p) {
>         if (!r) return false;
>         p.push_back(r);
>         if (r == x || path(r->left, x, p) || path(r->right, x, p)) return true;
>         p.pop_back();
>         return false;
>     }
>     void all(TreeNode* r, vector<TreeNode*>& out) {
>         if (!r) return;
>         out.push_back(r); all(r->left, out); all(r->right, out);
>     }
> public:
>     vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
>         vector<TreeNode*> pt, nodes;
>         path(root, target, pt);
>         all(root, nodes);
>         vector<int> res;
>         for (TreeNode* v : nodes) {
>             vector<TreeNode*> pv;
>             path(root, v, pv);  // root-to-node path for every node: O(n) each
>             size_t common = 0;
>             while (common < pv.size() && common < pt.size() && pv[common] == pt[common]) common++;
>             if ((int)(pv.size() - common + pt.size() - common) == k) res.push_back(v->val);
>         }
>         return res;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> parent = map from node to parent (one DFS)
> BFS from target over left, right and parent, with a visited set
> after k levels, return the values of the nodes in the queue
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
>     void parents(TreeNode* r, TreeNode* p, unordered_map<TreeNode*, TreeNode*>& par) {
>         if (!r) return;
>         par[r] = p;
>         parents(r->left, r, par);
>         parents(r->right, r, par);
>     }
> public:
>     vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
>         unordered_map<TreeNode*, TreeNode*> par;
>         parents(root, nullptr, par);
>         unordered_set<TreeNode*> seen = {target};
>         queue<TreeNode*> q; q.push(target);
>         for (int d = 0; d < k && !q.empty(); d++) {
>             for (int sz = q.size(); sz > 0; sz--) {
>                 TreeNode* x = q.front(); q.pop();
>                 for (TreeNode* nb : {x->left, x->right, par[x]})  // tree as an undirected graph
>                     if (nb && seen.insert(nb).second) q.push(nb);
>             }
>         }
>         vector<int> res;
>         while (!q.empty()) { res.push_back(q.front()->val); q.pop(); }
>         return res;
>     }
> };
> ```

---
[[287-find-the-position-of-a-substring-within-a-string|← Prev]] · [[00-index|All Problems]] · [[289-check-if-a-number-is-power-of-2-or-not|Next →]]
