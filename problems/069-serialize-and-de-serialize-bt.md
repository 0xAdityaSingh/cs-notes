---
number: 69
title: "Serialize and Deserialize Binary Tree"
difficulty: Pro
topics: [Binary Trees, Design]
tags: [dsa, binary-trees, design]
status: todo
---
# Serialize and Deserialize Binary Tree

<span class="badge pro">Pro</span> <span class="badge topic">Binary Trees</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a `Codec` that converts a binary tree to a **string** (`serialize`) and rebuilds the **identical** tree from that string (`deserialize`). Any format works, as long as `deserialize(serialize(root))` gives back the same structure and values.

## Examples

> [!example] Example 1
> **Input:** `root = [1, 2, 3, null, null, 4, 5]`
> **Output:** `[1, 2, 3, null, null, 4, 5]`
> **Explanation:** The rebuilt tree matches the original.
> ![[tree-b1054629.svg]]

> [!example] Example 2
> **Input:** `root = []`
> **Output:** `[]`
> **Explanation:** An empty tree round-trips to an empty tree.

> [!example] Example 3
> **Input:** `root = [-1, null, -2]`
> **Output:** `[-1, null, -2]`
> **Explanation:** Negative values and missing left children must survive.

## Constraints

- `0 <= number of nodes <= 10^4`
- `-1000 <= Node.val <= 1000`

## Hints

> [!tip]- Hint 1
> A traversal alone (like inorder) is ambiguous. You must also record **where the nulls are**.

> [!tip]- Hint 2
> Write a **preorder** traversal with a marker (e.g. `#`) for every null child. Reading it back in the same preorder order rebuilds the tree recursively in O(n).

## Brute Force

> [!note]- Pseudo Code
> ```
> // store the tree as a heap array: node at index i has children at 2i+1, 2i+2
> serialize: walk the tree, place each value at its heap index, "#" for gaps,
>            join all slots (up to the deepest node) with commas
> deserialize: split the string; slot i becomes a node if not "#",
>              link slot i to slots 2i+1 and 2i+2
> ```

> [!info] Complexity
> **Time:** `O(2^h): a skewed tree of n nodes needs 2^n slots` · **Space:** `O(2^h)`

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
> class Codec {
>     void place(TreeNode* node, long long idx, map<long long, int>& slots) {
>         if (!node) return;
>         slots[idx] = node->val;
>         place(node->left, 2 * idx + 1, slots);
>         place(node->right, 2 * idx + 2, slots);
>     }
> public:
>     // ponytail: heap-index layout blows up on skewed trees (2^h slots); fine for balanced inputs only
>     string serialize(TreeNode* root) {
>         map<long long, int> slots;
>         place(root, 0, slots);
>         if (slots.empty()) return "";
>         long long last = slots.rbegin()->first;
>         string out;
>         for (long long i = 0; i <= last; i++) {
>             if (i) out += ',';
>             auto it = slots.find(i);
>             out += it == slots.end() ? "#" : to_string(it->second);
>         }
>         return out;
>     }
>     TreeNode* deserialize(string data) {
>         if (data.empty()) return nullptr;
>         vector<TreeNode*> nodes;
>         stringstream ss(data);
>         string tok;
>         while (getline(ss, tok, ',')) nodes.push_back(tok == "#" ? nullptr : new TreeNode(stoi(tok)));
>         for (size_t i = 0; i < nodes.size(); i++) {
>             if (!nodes[i]) continue;
>             if (2 * i + 1 < nodes.size()) nodes[i]->left = nodes[2 * i + 1];
>             if (2 * i + 2 < nodes.size()) nodes[i]->right = nodes[2 * i + 2];
>         }
>         return nodes[0];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> serialize(node):
>     if node is null: append "#,"; return
>     append node.val + ","
>     serialize(node.left); serialize(node.right)
>
> deserialize(tokens):
>     tok = next token
>     if tok == "#": return null
>     node = new Node(tok)
>     node.left = deserialize(tokens)
>     node.right = deserialize(tokens)
>     return node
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
> class Codec {
>     void write(TreeNode* node, string& out) {
>         if (!node) { out += "#,"; return; }
>         out += to_string(node->val) + ',';
>         write(node->left, out);
>         write(node->right, out);
>     }
>     TreeNode* read(stringstream& ss) {
>         string tok;
>         getline(ss, tok, ',');
>         if (tok == "#") return nullptr;
>         TreeNode* node = new TreeNode(stoi(tok));
>         node->left = read(ss);   // preorder: left subtree comes next
>         node->right = read(ss);
>         return node;
>     }
> public:
>     string serialize(TreeNode* root) {
>         string out;
>         write(root, out);
>         return out;
>     }
>     TreeNode* deserialize(string data) {
>         stringstream ss(data);
>         return read(ss);
>     }
> };
> ```

---
[[068-implement-queue-using-stack|← Prev]] · [[00-index|All Problems]] · [[070-rotate-matrix-by-90-degrees|Next →]]
