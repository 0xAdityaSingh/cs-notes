---
number: 157
title: "Find Middle of Linked List"
difficulty: Basic
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Find Middle of Linked List

<span class="badge basic">Basic</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given the `head` of a singly linked list, return the **middle node**.
> - If there are two middle nodes, return the **second** one.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`
> **Output:** `3`
> **Explanation:** The list from node 3: `3 -> 4 -> 5`.

> [!example] Example 2
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5 -> 6`
> **Output:** `4`
> **Explanation:** Two middles (3 and 4); return the second.

> [!example] Example 3
> **Input:** `head = 7`
> **Output:** `7`
> **Explanation:** A single node is its own middle.

## Constraints

- `1 <= number of nodes <= 100`
- `1 <= Node.val <= 100`

## Hints

> [!tip]- Hint 1
> Counting the nodes first and then walking `count / 2` steps works, but takes two passes.

> [!tip]- Hint 2
> Move a **slow** pointer one step and a **fast** pointer two steps at a time. When `fast` reaches the end, `slow` is at the middle.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = number of nodes
> node = head
> repeat count / 2 times: node = node.next
> return node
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
>     ListNode* middleNode(ListNode* head) {
>         int count = 0;
>         for (ListNode* p = head; p; p = p->next) count++;  // first pass: length
>         ListNode* node = head;
>         for (int i = 0; i < count / 2; i++) node = node->next;
>         return node;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> slow = head, fast = head
> while fast != null and fast.next != null:
>     slow = slow.next
>     fast = fast.next.next
> return slow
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
>     ListNode* middleNode(ListNode* head) {
>         ListNode *slow = head, *fast = head;
>         while (fast && fast->next) {
>             slow = slow->next;
>             fast = fast->next->next;  // twice as fast: ends when slow is halfway
>         }
>         return slow;
>     }
> };
> ```

---
[[156-z-function|← Prev]] · [[00-index|All Problems]] · [[158-implement-max-heap|Next →]]
