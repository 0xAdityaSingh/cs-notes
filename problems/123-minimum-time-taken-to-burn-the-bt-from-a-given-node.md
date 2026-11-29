---
number: 123
title: "Minimum Time to Burn a Binary Tree From a Node"
difficulty: Pro
topics: [Binary Trees, BFS]
tags: [dsa, binary-trees, bfs]
status: todo
---
# Minimum Time to Burn a Binary Tree From a Node

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">BFS</span>

> [!abstract] Problem
> A fire starts at the node with value `target` in a binary tree (values are unique). Each second, the fire spreads from every burning node to its **parent and children**.
>
> Return the number of seconds until the **whole tree** is burning.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, 4, 5, null, 6]`, `target = 5`
> **Output:** `4`
> **Explanation:** 5 burns at 0, 2 at 1, then 4 and 1 at 2, 3 at 3 and 6 at 4.
> ![[tree-f3692e44.svg]]

> [!example] Example 2
> **Input:** `root = [1, 2, 3]`, `target = 1`
> **Output:** `1`

> [!example] Example 3
> **Input:** `root = [1]`, `target = 1`
> **Output:** `0`
> **Explanation:** Only one node, already burning.

## Constraints

- `1 <= number of nodes <= 10^5`
- All values are unique and `target` exists.

## Hints

> [!tip]- Hint 1
> The answer is the largest distance from `target` to any node, but paths can go **up** through parents, which tree pointers don't allow.

> [!tip]- Hint 2
> Record each node's **parent** in one traversal, then run a BFS from the target over the undirected graph (left, right, parent). The number of BFS levels minus one is the answer.

## Brute Force

> [!note]- Pseudo Code
> ```
> pathT = root-to-target path
> answer = 0
> for every node v:
>     pathV = root-to-v path
>     common = length of the shared prefix of pathT and pathV
>     dist = (len(pathT) - common) + (len(pathV) - common)
>     answer = max(answer, dist)
> return answer
> ```

> [!info] Complexity
> **Time:** `O(n · h)` · **Space:** `O(h)`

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
>     bool pathTo(TreeNode* r, int v, vector<TreeNode*>& path) {
>         if (!r) return false;
>         path.push_back(r);
>         if (r->val == v || pathTo(r->left, v, path) || pathTo(r->right, v, path)) return true;
>         path.pop_back();
>         return false;
>     }
>     void all(TreeNode* r, vector<TreeNode*>& out) { if (r) { out.push_back(r); all(r->left, out); all(r->right, out); } }
> public:
>     int minTime(TreeNode* root, int target) {
>         vector<TreeNode*> pt, nodes;
>         pathTo(root, target, pt);
>         all(root, nodes);
>         int best = 0;
>         for (TreeNode* v : nodes) {  // distance via the lowest common ancestor, path rebuilt per node
>             vector<TreeNode*> pv;
>             pathTo(root, v->val, pv);
>             size_t c = 0;
>             while (c < pt.size() && c < pv.size() && pt[c] == pv[c]) c++;
>             best = max(best, (int)(pt.size() - c + pv.size() - c));
>         }
>         return best;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> parent = map node -> parent (one BFS), also find the target node
> queue = [target], burned = {target}, time = -1
> while queue not empty:
>     time += 1
>     repeat queue.size times:
>         n = queue.pop_front()
>         for nb in (n.left, n.right, parent[n]): if nb and nb not burned: burn, push
> return time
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
> public:
>     int minTime(TreeNode* root, int target) {
>         unordered_map<TreeNode*, TreeNode*> parent;
>         TreeNode* start = nullptr;
>         queue<TreeNode*> q; q.push(root);
>         while (!q.empty()) {  // record parents and locate the target
>             TreeNode* n = q.front(); q.pop();
>             if (n->val == target) start = n;
>             if (n->left) { parent[n->left] = n; q.push(n->left); }
>             if (n->right) { parent[n->right] = n; q.push(n->right); }
>         }
>         unordered_set<TreeNode*> burned = {start};
>         q.push(start);
>         int time = -1;
>         while (!q.empty()) {  // each BFS level is one second
>             time++;
>             for (int s = q.size(); s > 0; s--) {
>                 TreeNode* n = q.front(); q.pop();
>                 for (TreeNode* nb : {n->left, n->right, parent.count(n) ? parent[n] : nullptr})
>                     if (nb && burned.insert(nb).second) q.push(nb);
>             }
>         }
>         return time;
>     }
> };
> ```

---
[[122-two-sum-in-bst|← Prev]] · [[00-index|All Problems]] · [[124-sort-ll|Next →]]
