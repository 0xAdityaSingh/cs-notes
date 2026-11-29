---
number: 65
title: "Merge Two Sorted Lists"
difficulty: Basic
topics: [Linked List]
tags: [dsa, linked-list]
status: todo
---
# Merge Two Sorted Lists

<span class="badge basic">Basic</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> Given the heads of two **sorted** linked lists `list1` and `list2`, merge them into one sorted list by **splicing together** their nodes, and return the head of the merged list.

## Examples

> [!example] Example 1
> **Input:** `list1 = 1 -> 2 -> 4`, `list2 = 1 -> 3 -> 4`
> **Output:** `1 -> 1 -> 2 -> 3 -> 4 -> 4`

> [!example] Example 2
> **Input:** `list1 = []`, `list2 = []`
> **Output:** `[]`

> [!example] Example 3
> **Input:** `list1 = []`, `list2 = 0`
> **Output:** `0`
> **Explanation:** One empty list: the result is just the other list.

## Constraints

- `0 <= number of nodes in each list <= 50`
- `-100 <= Node.val <= 100`
- Both lists are sorted in non-decreasing order.

## Hints

> [!tip]- Hint 1
> The simplest idea: collect every value, sort them, and build a new list. That ignores the fact that both lists are already sorted.

> [!tip]- Hint 2
> Use a **dummy head** and a tail pointer. Repeatedly attach the smaller of the two current nodes, then attach whatever remains of the non-empty list.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = all values from list1 and list2
> sort vals
> build a new list from vals and return it
> ```

> [!info] Complexity
> **Time:** `O((n + m) log(n + m))` · **Space:** `O(n + m)`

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
>     ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
>         vector<int> vals;
>         for (ListNode* p = list1; p; p = p->next) vals.push_back(p->val);
>         for (ListNode* p = list2; p; p = p->next) vals.push_back(p->val);
>         sort(vals.begin(), vals.end());  // ignores that the inputs are already sorted
>         ListNode dummy(0);
>         ListNode* tail = &dummy;
>         for (int v : vals) tail = tail->next = new ListNode(v);
>         return dummy.next;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dummy = new node, tail = dummy
> while list1 and list2:
>     if list1.val <= list2.val: tail.next = list1, list1 = list1.next
>     else: tail.next = list2, list2 = list2.next
>     tail = tail.next
> tail.next = list1 if list1 else list2
> return dummy.next
> ```

> [!info] Complexity
> **Time:** `O(n + m)` · **Space:** `O(1): reuses the existing nodes`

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
>     ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
>         ListNode dummy(0);
>         ListNode* tail = &dummy;
>         while (list1 && list2) {
>             if (list1->val <= list2->val) { tail->next = list1; list1 = list1->next; }
>             else { tail->next = list2; list2 = list2->next; }
>             tail = tail->next;
>         }
>         tail->next = list1 ? list1 : list2;  // append the leftover run
>         return dummy.next;
>     }
> };
> ```

---
[[064-alien-dictionary|← Prev]] · [[00-index|All Problems]] · [[066-edit-distance|Next →]]
