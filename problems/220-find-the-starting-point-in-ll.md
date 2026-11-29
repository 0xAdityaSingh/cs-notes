---
number: 220
title: "Find the Starting Point in LL"
difficulty: Core
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Find the Starting Point in LL

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given the `head` of a linked list, return the **node where the cycle begins**. If there is no cycle, return `null`.
> - `pos` in the examples is the index the tail connects back to; it is not passed to your function.
> - Don't modify the list.

## Examples

> [!example] Example 1
> **Input:** `head = [3, 2, 0, -4]`, `pos = 1`
> **Output:** the node with value `2` (index 1)
> **Explanation:** The tail `-4` points back to index 1.

> [!example] Example 2
> **Input:** `head = [1, 2]`, `pos = 0`
> **Output:** the node with value `1` (index 0)

> [!example] Example 3
> **Input:** `head = [1]`, `pos = -1`
> **Output:** `null`
> **Explanation:** No cycle.

## Constraints

- `0 <= number of nodes <= 10^4`
- `-10^5 <= Node.val <= 10^5`
- `pos` is `-1` or a valid index

## Hints

> [!tip]- Hint 1
> The first node you visit twice is the start of the cycle, so remembering visited nodes works but needs O(n) space.

> [!tip]- Hint 2
> Run Floyd's slow/fast pointers until they meet. Then move one pointer back to `head` and step both one at a time: they meet exactly at the cycle's start.

## Brute Force

> [!note]- Pseudo Code
> ```
> seen = empty set of nodes
> node = head
> while node != null:
>     if node in seen: return node
>     seen.add(node)
>     node = node.next
> return null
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
>     ListNode* detectCycle(ListNode* head) {
>         unordered_set<ListNode*> seen;
>         for (ListNode* n = head; n; n = n->next)
>             if (!seen.insert(n).second) return n;  // first repeat = cycle start
>         return nullptr;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> slow = fast = head
> while fast and fast.next:
>     slow = slow.next; fast = fast.next.next
>     if slow == fast:
>         slow = head
>         while slow != fast: slow = slow.next; fast = fast.next
>         return slow
> return null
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
>     ListNode* detectCycle(ListNode* head) {
>         ListNode *slow = head, *fast = head;
>         while (fast && fast->next) {
>             slow = slow->next;
>             fast = fast->next->next;
>             if (slow == fast) {          // inside the cycle
>                 slow = head;             // distance head->start == meet->start (mod cycle length)
>                 while (slow != fast) { slow = slow->next; fast = fast->next; }
>                 return slow;
>             }
>         }
>         return nullptr;
>     }
> };
> ```

---
[[219-target-sum|← Prev]] · [[00-index|All Problems]] · [[221-construct-a-bt-from-postorder-and-inorder|Next →]]
