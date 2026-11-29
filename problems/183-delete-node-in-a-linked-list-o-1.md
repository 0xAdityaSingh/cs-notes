---
number: 183
title: "Delete Node in a Linked List O(1)"
difficulty: Core
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Delete Node in a Linked List O(1)

<span class="badge core">Core</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> You're given a pointer to a node `node` in a singly linked list, but **not** the head. Delete that node from the list.
> - `node` is guaranteed **not** to be the last node.
> - "Deleting" means the list's values, read from the head, no longer contain `node`'s value at that position.

## Examples

> [!example] Example 1
> **Input:** `head = 4 -> 5 -> 1 -> 9`, `node = 5`
> **Output:** `4 -> 1 -> 9`

> [!example] Example 2
> **Input:** `head = 4 -> 5 -> 1 -> 9`, `node = 1`
> **Output:** `4 -> 5 -> 9`

> [!example] Example 3
> **Input:** `head = 1 -> 2`, `node = 1`
> **Output:** `2`
> **Explanation:** Deleting the first node of a two-node list.

## Constraints

- `2 <= number of nodes <= 1000`
- `-1000 <= Node.val <= 1000`
- All values are unique; `node` is not the tail.

## Hints

> [!tip]- Hint 1
> Without the head you can't reach the previous node to re-link it. What can you change instead?

> [!tip]- Hint 2
> Copy the **next** node's value into `node`, then unlink the next node. The list now looks as if `node` itself was removed.

## Brute Force

> [!note]- Pseudo Code
> ```
> cur = node
> while cur.next.next != null:       // shift every later value one step left
>     cur.val = cur.next.val
>     cur = cur.next
> cur.val = cur.next.val
> cur.next = null                     // drop the old tail
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> /*
> struct ListNode {
>     int val;
>     ListNode* next;
>     ListNode(int x) : val(x), next(nullptr) {}
> };
> */
> class Solution {
> public:
>     void deleteNode(ListNode* node) {
>         ListNode* cur = node;
>         while (cur->next->next) {   // shift all following values left by one
>             cur->val = cur->next->val;
>             cur = cur->next;
>         }
>         cur->val = cur->next->val;
>         delete cur->next;
>         cur->next = nullptr;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> nxt = node.next
> node.val = nxt.val
> node.next = nxt.next
> free nxt
> ```

> [!info] Complexity
> **Time:** `O(1)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> /*
> struct ListNode {
>     int val;
>     ListNode* next;
>     ListNode(int x) : val(x), next(nullptr) {}
> };
> */
> class Solution {
> public:
>     void deleteNode(ListNode* node) {
>         ListNode* nxt = node->next;
>         node->val = nxt->val;    // become the next node
>         node->next = nxt->next;  // and skip over it
>         delete nxt;
>     }
> };
> ```

---
[[182-pre-post-inorder-in-one-traversal|← Prev]] · [[00-index|All Problems]] · [[184-m-coloring-problem|Next →]]
