---
number: 78
title: "Merge K Sorted Lists"
difficulty: Pro
topics: [Heaps, Linked List]
tags: [dsa, heaps, linked-list]
status: todo
---
# Merge K Sorted Lists

<span class="badge pro">Pro</span> <span class="badge topic">Heaps</span> <span class="badge topic">Linked List</span>

> [!abstract] Problem
> You're given an array of `k` linked lists, each sorted in ascending order. **Merge them into one sorted linked list** and return its head.

## Examples

> [!example] Example 1
> **Input:** `lists = [[1,4,5],[1,3,4],[2,6]]`
> **Output:** `[1,1,2,3,4,4,5,6]`

> [!example] Example 2
> **Input:** `lists = []`
> **Output:** `[]`
> **Explanation:** No lists at all.

> [!example] Example 3
> **Input:** `lists = [[]]`
> **Output:** `[]`
> **Explanation:** One empty list.

## Constraints

- `0 <= k <= 10^4`
- `0 <= total number of nodes <= 10^4`
- `-10^4 <= Node.val <= 10^4`
- Each list is sorted ascending.

## Hints

> [!tip]- Hint 1
> Collecting every value and sorting works, but ignores that each list is already sorted.

> [!tip]- Hint 2
> Keep a **min-heap** holding the current head of each list. Pop the smallest node, append it to the result, and push its `next`. The heap never holds more than `k` nodes.

## Brute Force

> [!note]- Pseudo Code
> ```
> values = every value from every list
> sort values
> build a new linked list from values
> ```

> [!info] Complexity
> **Time:** `O(N log N), N = total nodes` · **Space:** `O(N)`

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
>     ListNode* mergeKLists(vector<ListNode*>& lists) {
>         vector<int> values;
>         for (ListNode* head : lists)
>             for (ListNode* p = head; p; p = p->next) values.push_back(p->val);
>         sort(values.begin(), values.end());
>         ListNode dummy(0), *tail = &dummy;
>         for (int v : values) tail = tail->next = new ListNode(v);
>         return dummy.next;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> heap = min-heap of the non-null heads, keyed by value
> tail = dummy
> while heap not empty:
>     node = heap.pop()
>     tail.next = node; tail = node
>     if node.next: heap.push(node.next)
> return dummy.next
> ```

> [!info] Complexity
> **Time:** `O(N log k)` · **Space:** `O(k)`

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
>     ListNode* mergeKLists(vector<ListNode*>& lists) {
>         auto cmp = [](ListNode* a, ListNode* b) { return a->val > b->val; };
>         priority_queue<ListNode*, vector<ListNode*>, decltype(cmp)> heap(cmp);
>         for (ListNode* head : lists) if (head) heap.push(head);
>         ListNode dummy(0), *tail = &dummy;
>         while (!heap.empty()) {
>             ListNode* node = heap.top(); heap.pop();
>             tail = tail->next = node;          // reuse the existing node
>             if (node->next) heap.push(node->next);
>         }
>         return dummy.next;
>     }
> };
> ```

---
[[077-search-in-a-2d-matrix|← Prev]] · [[00-index|All Problems]] · [[079-longest-common-prefix|Next →]]
