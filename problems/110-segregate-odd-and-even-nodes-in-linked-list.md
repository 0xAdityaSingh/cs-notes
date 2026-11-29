---
number: 110
title: "Segregate Odd and Even Nodes in Linked List"
difficulty: Core
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Segregate Odd and Even Nodes in Linked List

<span class="badge core">Core</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> Given the `head` of a singly linked list, put all nodes at **odd positions** (1st, 3rd, 5th, ...) first, followed by all nodes at **even positions**, and return the new head.
> - Positions are counted from 1; they refer to node order, not values.
> - Keep the relative order within each group.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 3 -> 4 -> 5`
> **Output:** `1 -> 3 -> 5 -> 2 -> 4`

> [!example] Example 2
> **Input:** `head = 2 -> 1 -> 3 -> 5 -> 6 -> 4 -> 7`
> **Output:** `2 -> 3 -> 6 -> 7 -> 1 -> 5 -> 4`
> **Explanation:** Positions 1, 3, 5, 7 hold `2, 3, 6, 7`.

> [!example] Example 3
> **Input:** `head = []`
> **Output:** `[]`
> **Explanation:** Empty list.

## Constraints

- `0 <= number of nodes <= 10^4`
- `-10^6 <= Node.val <= 10^6`

## Hints

> [!tip]- Hint 1
> Copying values into an array, reordering, and writing them back is easy but uses O(n) extra space.

> [!tip]- Hint 2
> Keep two chains while walking the list once: `odd` and `even`. Link `odd.next = even.next`, then `even.next = odd.next`, advancing both; finally attach the even chain's head after the last odd node.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = values in list order
> reordered = vals at even indices (0, 2, ...) then vals at odd indices
> write reordered back into the nodes in order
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
>     ListNode* oddEvenList(ListNode* head) {
>         vector<int> vals;
>         for (ListNode* p = head; p; p = p->next) vals.push_back(p->val);
>         vector<int> reordered;
>         for (size_t i = 0; i < vals.size(); i += 2) reordered.push_back(vals[i]);  // positions 1, 3, 5...
>         for (size_t i = 1; i < vals.size(); i += 2) reordered.push_back(vals[i]);  // positions 2, 4, 6...
>         size_t i = 0;
>         for (ListNode* p = head; p; p = p->next) p->val = reordered[i++];  // rewrites values, not links
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> if head is null: return null
> odd = head, even = head.next, evenHead = even
> while even != null and even.next != null:
>     odd.next = even.next;  odd = odd.next
>     even.next = odd.next;  even = even.next
> odd.next = evenHead
> return head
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
>     ListNode* oddEvenList(ListNode* head) {
>         if (!head) return nullptr;
>         ListNode *odd = head, *even = head->next, *evenHead = even;
>         while (even && even->next) {
>             odd->next = even->next;  // skip over the even node
>             odd = odd->next;
>             even->next = odd->next;
>             even = even->next;
>         }
>         odd->next = evenHead;  // odd chain, then even chain
>         return head;
>     }
> };
> ```

---
[[109-dijkstras-algorithm|← Prev]] · [[00-index|All Problems]] · [[111-combination-sum-ii|Next →]]
