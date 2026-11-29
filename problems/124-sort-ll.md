---
number: 124
title: "Sort LL"
difficulty: Core
topics: [Linked List, Sorting]
tags: [dsa, linked-list, sorting]
status: todo
---
# Sort LL

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Sorting</span>

> [!abstract] Problem
> Given the `head` of a singly linked list, return the list **sorted in ascending order**.

## Examples

> [!example] Example 1
> **Input:** `head = 4 -> 2 -> 1 -> 3`
> **Output:** `1 -> 2 -> 3 -> 4`

> [!example] Example 2
> **Input:** `head = -1 -> 5 -> 3 -> 4 -> 0`
> **Output:** `-1 -> 0 -> 3 -> 4 -> 5`

> [!example] Example 3
> **Input:** `head = []`
> **Output:** `[]`
> **Explanation:** An empty list is already sorted.

## Constraints

- `0 <= number of nodes <= 5 · 10^4`
- `-10^5 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> Copying values into an array, sorting and writing them back works but uses O(n) extra space.

> [!tip]- Hint 2
> **Merge sort** fits linked lists: find the middle with slow/fast pointers, split, sort each half recursively, and merge two sorted lists by relinking nodes.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = all node values
> sort vals
> write vals back into the nodes in order
> return head
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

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
>     ListNode* sortList(ListNode* head) {
>         vector<int> vals;
>         for (ListNode* p = head; p; p = p->next) vals.push_back(p->val);
>         sort(vals.begin(), vals.end());
>         int i = 0;
>         for (ListNode* p = head; p; p = p->next) p->val = vals[i++];  // rewrite values, links unchanged
>         return head;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> sort(head):
>     if head is null or head.next is null: return head
>     split at the middle (slow/fast pointers)
>     return merge(sort(left), sort(right))
> merge(a, b): repeatedly attach the smaller head to a dummy tail
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(log n) recursion`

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
>     ListNode* merge(ListNode* a, ListNode* b) {
>         ListNode dummy(0); ListNode* tail = &dummy;
>         while (a && b) {
>             if (a->val <= b->val) { tail->next = a; a = a->next; }
>             else { tail->next = b; b = b->next; }
>             tail = tail->next;
>         }
>         tail->next = a ? a : b;
>         return dummy.next;
>     }
> public:
>     ListNode* sortList(ListNode* head) {
>         if (!head || !head->next) return head;
>         ListNode *slow = head, *fast = head->next;
>         while (fast && fast->next) { slow = slow->next; fast = fast->next->next; }
>         ListNode* right = slow->next;
>         slow->next = nullptr;  // cut the list in two
>         return merge(sortList(head), sortList(right));
>     }
> };
> ```

---
[[123-minimum-time-taken-to-burn-the-bt-from-a-given-node|← Prev]] · [[00-index|All Problems]] · [[125-ninjas-training|Next →]]
