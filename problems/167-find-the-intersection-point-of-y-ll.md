---
number: 167
title: "Find the Intersection Point of Y Linked Lists"
difficulty: Core
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Find the Intersection Point of Y Linked Lists

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Two singly linked lists merge at some node and share every node after it, forming a **Y** shape. Given both heads, return the **first shared node**, or `null` if the lists never meet.
> - Compare nodes by **identity** (address), not by value.
> - The lists must keep their original structure.

## Examples

> [!example] Example 1
> **Input:** `A = 4 -> 1 -> 8 -> 4 -> 5`, `B = 5 -> 6 -> 1 -> 8 -> 4 -> 5`, shared from node `8`
> **Output:** `8`
> **Explanation:** Both lists share `8 -> 4 -> 5`.

> [!example] Example 2
> **Input:** `A = 1 -> 9 -> 1 -> 2 -> 4`, `B = 3 -> 2 -> 4`, shared from node `2`
> **Output:** `2`

> [!example] Example 3
> **Input:** `A = 2 -> 6 -> 4`, `B = 1 -> 5`, no shared nodes
> **Output:** `null`
> **Explanation:** The lists are separate.

## Constraints

- `1 <= nodes in each list <= 3 * 10^4`
- `1 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Checking every node of A against every node of B is O(n·m). The trouble is only that the two heads may be at different distances from the merge point.

> [!tip]- Hint 2
> Walk two pointers; when one reaches the end, restart it at the **other** list's head. After at most `n + m` steps both have travelled the same distance, so they meet at the intersection (or both hit `null`).

## Brute Force

> [!note]- Pseudo Code
> ```
> for a in list A:
>     for b in list B:
>         if a == b: return a        // same node object
> return null
> ```

> [!info] Complexity
> **Time:** `O(n·m)` · **Space:** `O(1)`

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
>     ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
>         for (ListNode* a = headA; a; a = a->next)
>             for (ListNode* b = headB; b; b = b->next)
>                 if (a == b) return a;  // compare addresses, not values
>         return nullptr;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> a = headA, b = headB
> while a != b:
>     a = (a == null) ? headB : a.next
>     b = (b == null) ? headA : b.next
> return a
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(1)`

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
>     ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
>         ListNode *a = headA, *b = headB;
>         while (a != b) {
>             a = a ? a->next : headB;  // switching lists equalises the path lengths
>             b = b ? b->next : headA;
>         }
>         return a;  // the meeting node, or nullptr
>     }
> };
> ```

---
[[166-power-set|← Prev]] · [[00-index|All Problems]] · [[168-postorder-traversal|Next →]]
