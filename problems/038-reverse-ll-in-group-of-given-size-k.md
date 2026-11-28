---
number: 38
title: "Reverse LL in Group of Given Size K"
difficulty: Pro
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Reverse LL in Group of Given Size K

<span class="badge pro">Pro</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> Given the `head` of a linked list and an integer `k`, reverse the nodes of the list **k at a time** and return the new head.
> - If the number of remaining nodes is less than `k`, leave them as they are.
> - Change the links, not just the values.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`, `k = 2`
> **Output:** `2 -> 1 -> 4 -> 3 -> 5`
> **Explanation:** `5` is left alone.

> [!example] Example 2
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`, `k = 3`
> **Output:** `3 -> 2 -> 1 -> 4 -> 5`

> [!example] Example 3
> **Input:** `head = 1 -> 2`, `k = 1`
> **Output:** `1 -> 2`
> **Explanation:** Groups of one don't change anything.

## Constraints

- `1 <= k <= number of nodes <= 5000`
- `0 <= Node.val <= 1000`

## Hints

> [!tip]- Hint 1
> Copying values into an array, reversing chunks and writing them back is easy but uses O(n) space and only moves values.

> [!tip]- Hint 2
> Before reversing a group, check that `k` nodes exist. Reverse those `k` links, then connect the previous group's tail to the new group head and repeat.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = all node values in an array
> for each full block of k in vals: reverse that block
> write vals back into the nodes in order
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
> class Solution {
> public:
>     ListNode* reverseKGroup(ListNode* head, int k) {
>         vector<int> vals;
>         for (ListNode* p = head; p; p = p->next) vals.push_back(p->val);
>         for (int i = 0; i + k <= (int)vals.size(); i += k)
>             reverse(vals.begin() + i, vals.begin() + i + k);
>         int i = 0;
>         for (ListNode* p = head; p; p = p->next) p->val = vals[i++];  // swaps values, not links
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dummy.next = head, groupPrev = dummy
> loop:
>     kth = node k steps after groupPrev; if missing: break
>     groupNext = kth.next
>     reverse the nodes from groupPrev.next up to kth
>     first = groupPrev.next
>     groupPrev.next = kth          // new group head
>     first.next = groupNext        // old head is now the tail
>     groupPrev = first
> return dummy.next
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
>     ListNode* reverseKGroup(ListNode* head, int k) {
>         ListNode dummy(0);
>         dummy.next = head;
>         ListNode* groupPrev = &dummy;
>         while (true) {
>             ListNode* kth = groupPrev;
>             for (int i = 0; i < k && kth; i++) kth = kth->next;
>             if (!kth) break;  // fewer than k nodes left
>             ListNode* groupNext = kth->next;
>             ListNode *prev = groupNext, *curr = groupPrev->next;
>             while (curr != groupNext) {  // standard reversal, tail points at groupNext
>                 ListNode* next = curr->next;
>                 curr->next = prev;
>                 prev = curr;
>                 curr = next;
>             }
>             ListNode* first = groupPrev->next;  // now the group's tail
>             groupPrev->next = kth;
>             groupPrev = first;
>         }
>         return dummy.next;
>     }
> };
> ```

---
[[037-word-ladder-i|← Prev]] · [[00-index|All Problems]] · [[039-largest-rectangle-in-a-histogram|Next →]]
