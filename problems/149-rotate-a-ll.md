---
number: 149
title: "Rotate a LL"
difficulty: Core
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Rotate a LL

<span class="badge core">Core</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> Given the `head` of a linked list, **rotate the list to the right by `k` places**: each rotation moves the last node to the front.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`, `k = 2`
> **Output:** `4 -> 5 -> 1 -> 2 -> 3`

> [!example] Example 2
> **Input:** `head = 0 -> 1 -> 2`, `k = 4`
> **Output:** `2 -> 0 -> 1`
> **Explanation:** Rotating by 4 is the same as rotating by 4 mod 3 = 1.

> [!example] Example 3
> **Input:** `head = []`, `k = 3`
> **Output:** `[]`
> **Explanation:** An empty list stays empty.

## Constraints

- `0 <= number of nodes <= 500`
- `-100 <= Node.val <= 100`
- `0 <= k <= 2 * 10^9`

## Hints

> [!tip]- Hint 1
> Rotating by the list length gives the same list back, so only `k mod n` rotations matter.

> [!tip]- Hint 2
> Link the tail to the head to form a ring, walk `n - k % n` steps from the old tail, and cut the ring there: the next node is the new head.

## Brute Force

> [!note]- Pseudo Code
> ```
> if head is null: return head
> n = length, k = k mod n
> repeat k times:
>     walk to the second-last node
>     move the last node to the front
> return head
> ```

> [!info] Complexity
> **Time:** `O(n · min(k, n))` · **Space:** `O(1)`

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
>     ListNode* rotateRight(ListNode* head, int k) {
>         if (!head || !head->next) return head;
>         int n = 0;
>         for (ListNode* p = head; p; p = p->next) n++;
>         k %= n;
>         while (k--) {  // one rotation per step
>             ListNode* prev = head;
>             while (prev->next->next) prev = prev->next;
>             ListNode* last = prev->next;
>             prev->next = nullptr;
>             last->next = head;
>             head = last;
>         }
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if head is null: return head
> find tail and length n
> k = k mod n; if k == 0: return head
> tail.next = head                 // make a ring
> newTail = node at position n - k - 1 (0-based)
> newHead = newTail.next
> newTail.next = null
> return newHead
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
> class Solution {
> public:
>     ListNode* rotateRight(ListNode* head, int k) {
>         if (!head || !head->next) return head;
>         int n = 1;
>         ListNode* tail = head;
>         while (tail->next) { tail = tail->next; n++; }
>         k %= n;
>         if (k == 0) return head;
>         tail->next = head;  // close the ring
>         ListNode* newTail = head;
>         for (int i = 0; i < n - k - 1; i++) newTail = newTail->next;
>         ListNode* newHead = newTail->next;
>         newTail->next = nullptr;  // cut it
>         return newHead;
>     }
> };
> ```

---
[[148-longest-palindromic-subsequence|← Prev]] · [[00-index|All Problems]] · [[150-minimum-number-of-platforms-required-for-a-railway|Next →]]
