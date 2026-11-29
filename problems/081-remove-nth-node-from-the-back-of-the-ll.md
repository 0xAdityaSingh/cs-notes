---
number: 81
title: "Remove Nth Node from the Back of the LL"
difficulty: Core
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Remove Nth Node from the Back of the LL

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given the `head` of a singly linked list and an integer `n`, remove the **n-th node from the end** of the list and return the head.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`, `n = 2`
> **Output:** `1 -> 2 -> 3 -> 5`
> **Explanation:** The 2nd node from the end is `4`.

> [!example] Example 2
> **Input:** `head = 1`, `n = 1`
> **Output:** `[]`
> **Explanation:** Removing the only node leaves an empty list.

> [!example] Example 3
> **Input:** `head = 1 -> 2`, `n = 2`
> **Output:** `2`
> **Explanation:** The node to remove is the head itself.

## Constraints

- `1 <= number of nodes <= 10^5`
- `1 <= n <= number of nodes`
- `0 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> The n-th node from the end is the `(length - n + 1)`-th node from the start. You can count the length first.

> [!tip]- Hint 2
> To do it in **one pass**, move a `fast` pointer `n` steps ahead, then move `fast` and `slow` together. When `fast` reaches the last node, `slow` is just before the node to delete. A dummy node handles deleting the head.

## Brute Force

> [!note]- Pseudo Code
> ```
> len = number of nodes
> if n == len: return head.next
> prev = node at position len - n (1-indexed)
> prev.next = prev.next.next
> return head
> ```

> [!info] Complexity
> **Time:** `O(n), two passes` · **Space:** `O(1)`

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
>     ListNode* removeNthFromEnd(ListNode* head, int n) {
>         int len = 0;
>         for (ListNode* p = head; p; p = p->next) len++;  // pass 1: count
>         if (n == len) return head->next;                 // remove the head
>         ListNode* prev = head;
>         for (int i = 1; i < len - n; i++) prev = prev->next;  // pass 2: stop before target
>         prev->next = prev->next->next;
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dummy.next = head
> fast = dummy, slow = dummy
> move fast n steps forward
> while fast.next != null:
>     fast = fast.next, slow = slow.next
> slow.next = slow.next.next
> return dummy.next
> ```

> [!info] Complexity
> **Time:** `O(n), one pass` · **Space:** `O(1)`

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
>     ListNode* removeNthFromEnd(ListNode* head, int n) {
>         ListNode dummy(0);
>         dummy.next = head;
>         ListNode *fast = &dummy, *slow = &dummy;
>         for (int i = 0; i < n; i++) fast = fast->next;  // gap of n nodes
>         while (fast->next) { fast = fast->next; slow = slow->next; }
>         slow->next = slow->next->next;                   // slow is just before the target
>         return dummy.next;
>     }
> };
> ```

---
[[080-check-if-two-trees-are-identical-or-not|← Prev]] · [[00-index|All Problems]] · [[082-accounts-merge|Next →]]
