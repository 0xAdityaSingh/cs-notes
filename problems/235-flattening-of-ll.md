---
number: 235
title: "Flattening of LL"
difficulty: Pro
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Flattening of LL

<span class="badge pro">Pro</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> You're given a linked list where every node has two pointers:
> - `next` points to the next node in the **main list**.
> - `bottom` points to a **sorted sub-list** hanging below that node (the node itself is the head of its sub-list).
>
> Every sub-list is sorted in ascending order. **Flatten** the structure into a single sorted list that uses only the `bottom` pointers (every `next` becomes `null`), and return its head.

## Examples

> [!example] Example 1
> **Input:** Columns `[5, 7, 8, 30]`, `[10, 20]`, `[19, 22, 50]`, `[28, 35, 40, 45]` (heads 5 → 10 → 19 → 28 via `next`)
> **Output:** `5 → 7 → 8 → 10 → 19 → 20 → 22 → 28 → 30 → 35 → 40 → 45 → 50`
> **Explanation:** All four sorted columns merged into one sorted list.

> [!example] Example 2
> **Input:** Columns `[1, 2, 3]`
> **Output:** `1 → 2 → 3`
> **Explanation:** A single column is already flat.

> [!example] Example 3
> **Input:** Empty list
> **Output:** `null`
> **Explanation:** Nothing to flatten.

## Constraints

- `0 <= number of nodes <= 5 * 10^4`
- `0 <= Node.val <= 10^5`
- Each `bottom` list is sorted ascending.

## Hints

> [!tip]- Hint 1
> The easy way ignores the structure: gather every value, sort them, and build a fresh list. But each column is already sorted.

> [!tip]- Hint 2
> Merging two sorted lists is the merge step of merge sort. Flatten the rest of the main list first, then merge it with the current column.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = []
> for each head h along next:
>     for each node along h's bottom chain: vals.append(node.val)
> sort vals
> build a new list from vals linked through bottom
> return its head
> ```

> [!info] Complexity
> **Time:** `O(N log N), N = total nodes` · **Space:** `O(N)`

> [!warning]- C++ Code
> ```cpp
> struct Item {
>     int val;
>     Item* next;    // next column head
>     Item* bottom;  // next node in this column
>     Item(int x) : val(x), next(nullptr), bottom(nullptr) {}
> };
>
> class Solution {
> public:
>     Item* flatten(Item* head) {
>         vector<int> vals;
>         for (Item* h = head; h; h = h->next)
>             for (Item* p = h; p; p = p->bottom) vals.push_back(p->val);
>         sort(vals.begin(), vals.end());
>         Item dummy(0);
>         Item* tail = &dummy;
>         for (int v : vals) tail = tail->bottom = new Item(v);  // builds a fresh list
>         return dummy.bottom;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> merge(a, b):          // two sorted bottom-lists
>     standard sorted-list merge through bottom pointers, set every next to null
> flatten(head):
>     if head is null or head.next is null: return head
>     rest = flatten(head.next)
>     return merge(head, rest)
> ```

> [!info] Complexity
> **Time:** `O(N · k), k = number of columns` · **Space:** `O(k) recursion, no new nodes`

> [!success]- C++ Code
> ```cpp
> struct Item {
>     int val;
>     Item* next;    // next column head
>     Item* bottom;  // next node in this column
>     Item(int x) : val(x), next(nullptr), bottom(nullptr) {}
> };
>
> class Solution {
>     Item* merge(Item* a, Item* b) {
>         Item dummy(0);
>         Item* tail = &dummy;
>         while (a && b) {
>             if (a->val <= b->val) { tail->bottom = a; a = a->bottom; }
>             else { tail->bottom = b; b = b->bottom; }
>             tail = tail->bottom;
>             tail->next = nullptr;
>         }
>         tail->bottom = a ? a : b;
>         for (Item* p = tail->bottom; p; p = p->bottom) p->next = nullptr;
>         return dummy.bottom;
>     }
> public:
>     Item* flatten(Item* head) {
>         if (!head || !head->next) { if (head) head->next = nullptr; return head; }
>         Item* rest = flatten(head->next);  // flatten everything to the right first
>         return merge(head, rest);
>     }
> };
> ```

---
[[234-flatten-binary-tree-to-linked-list|← Prev]] · [[00-index|All Problems]] · [[236-compare-version-numbers|Next →]]
