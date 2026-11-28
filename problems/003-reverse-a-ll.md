---
number: 3
title: "Reverse a Linked List"
difficulty: Core
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Reverse a Linked List

<span class="badge core">Core</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> Given the `head` of a singly linked list, **reverse** the list and return the new head.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`
> **Output:** `5 -> 4 -> 3 -> 2 -> 1`
> **Explanation:** Every link is flipped.

> [!example] Example 2
> **Input:** `head = 1 -> 2`
> **Output:** `2 -> 1`
> **Explanation:** Two nodes swap direction.

> [!example] Example 3
> **Input:** `head = []`
> **Output:** `[]`
> **Explanation:** An empty list stays empty.

## Constraints

- `0 <= number of nodes <= 10^5`
- `-10^4 <= Node.val <= 10^4`

## Hints

> [!tip]- Hint 1
> Copying values into an array and writing them back works, but uses **O(n)** extra space. Can you flip the `next` pointers **in place** instead?

> [!tip]- Hint 2
> Walk the list with three pointers: `prev`, `curr` and `next`. Save `curr->next` **before** you overwrite it with `prev`, then move both forward.

## Brute Force

> [!note]- Pseudo Code
> ```
> stack = empty
> node = head
> while node != null:
>     stack.push(node.val)
>     node = node.next
> node = head
> while node != null:
>     node.val = stack.pop()
>     node = node.next
> return head
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> /*
> struct ListNode {
>     int val;
>     ListNode* next;
>     ListNode(int x) : val(x), next(nullptr) {}
> };
> */
>
> class Solution {
> public:
>     ListNode* reverseList(ListNode* head) {
>         stack<int> vals;
>         for (ListNode* node = head; node; node = node->next)
>             vals.push(node->val);
>         for (ListNode* node = head; node; node = node->next) {
>             node->val = vals.top();  // last value pushed goes first
>             vals.pop();
>         }
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> prev = null
> curr = head
> while curr != null:
>     next = curr.next
>     curr.next = prev
>     prev = curr
>     curr = next
> return prev
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1)`

> [!success]- C++ Code
> ```cpp
> /*
> struct ListNode {
>     int val;
>     ListNode* next;
>     ListNode(int x) : val(x), next(nullptr) {}
> };
> */
>
> class Solution {
> public:
>     ListNode* reverseList(ListNode* head) {
>         ListNode* prev = nullptr;
>         ListNode* curr = head;
>         while (curr) {
>             ListNode* next = curr->next;  // save before overwriting
>             curr->next = prev;
>             prev = curr;
>             curr = next;
>         }
>         return prev;
>     }
> };
> ```

---
[[002-search-x-in-sorted-array|← Prev]] · [[00-index|All Problems]] · [[004-level-order-traversal|Next →]]
