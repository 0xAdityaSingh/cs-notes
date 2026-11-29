---
number: 260
title: "Delete the Middle Node of a Linked List"
difficulty: Core
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Delete the Middle Node of a Linked List

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given the `head` of a linked list, delete its **middle node** and return the head. For a list of size `n`, the middle is the node at 0-based index `⌊n / 2⌋` (the second middle when `n` is even). A single-node list becomes empty.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 3 -> 4 -> 7 -> 1 -> 2 -> 6`
> **Output:** `1 -> 3 -> 4 -> 1 -> 2 -> 6`
> **Explanation:** `n = 7`, index 3 holds `7`.

> [!example] Example 2
> **Input:** `head = 1 -> 2 -> 3 -> 4`
> **Output:** `1 -> 2 -> 4`
> **Explanation:** `n = 4`, index 2 holds `3`.

> [!example] Example 3
> **Input:** `head = 1`
> **Output:** `[]`
> **Explanation:** The only node is the middle.

## Constraints

- `1 <= n <= 10^5`
- `1 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Count the nodes, then walk to the node just **before** index `⌊n/2⌋` and unlink its next.

> [!tip]- Hint 2
> Do it in one pass with **slow and fast** pointers: start `fast` two steps ahead, move `slow` one and `fast` two at a time. When `fast` runs out, `slow` is right before the middle.

## Brute Force

> [!note]- Pseudo Code
> ```
> if head.next is null: return null
> n = length of the list
> prev = node at index n/2 - 1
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
>     ListNode* deleteMiddle(ListNode* head) {
>         if (!head->next) return nullptr;
>         int n = 0;
>         for (ListNode* p = head; p; p = p->next) n++;   // first pass: length
>         ListNode* prev = head;
>         for (int i = 0; i < n / 2 - 1; i++) prev = prev->next;
>         prev->next = prev->next->next;                 // unlink the middle
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if head.next is null: return null
> slow = head, fast = head.next.next
> while fast and fast.next:
>     slow = slow.next
>     fast = fast.next.next
> slow.next = slow.next.next
> return head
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
>     ListNode* deleteMiddle(ListNode* head) {
>         if (!head->next) return nullptr;
>         ListNode *slow = head, *fast = head->next->next;  // fast starts 2 ahead, so slow stops before the middle
>         while (fast && fast->next) {
>             slow = slow->next;
>             fast = fast->next->next;
>         }
>         slow->next = slow->next->next;
>         return head;
>     }
> };
> ```

---
[[259-design-hit-counter|← Prev]] · [[00-index|All Problems]] · [[261-max-consecutive-ones-iii|Next →]]
