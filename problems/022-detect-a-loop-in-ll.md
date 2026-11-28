---
number: 22
title: "Detect a Loop in LL"
difficulty: Core
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Detect a Loop in LL

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given the `head` of a linked list, return `true` if the list contains a **cycle** (some node can be reached again by following `next`), otherwise `false`.

## Examples

> [!example] Example 1
> **Input:** `head = 3 -> 2 -> 0 -> -4`, tail connects to node `2`
> **Output:** `true`

> [!example] Example 2
> **Input:** `head = 1 -> 2`, tail connects to node `1`
> **Output:** `true`

> [!example] Example 3
> **Input:** `head = 1`, no cycle
> **Output:** `false`

## Constraints

- `0 <= number of nodes <= 10^4`
- `-10^5 <= Node.val <= 10^5`

## Hints

> [!tip]- Hint 1
> If you remember every node you've visited, a cycle means you'll see one twice.

> [!tip]- Hint 2
> Use **two pointers**: `slow` moves 1 step, `fast` moves 2. If there's a cycle, `fast` eventually laps `slow` and they meet.

## Brute Force

> [!note]- Pseudo Code
> ```
> seen = empty set of node addresses
> node = head
> while node != null:
>     if node in seen: return true
>     seen.add(node)
>     node = node.next
> return false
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
>     bool hasCycle(ListNode* head) {
>         unordered_set<ListNode*> seen;
>         for (ListNode* node = head; node; node = node->next) {
>             if (seen.count(node)) return true;  // visited this node before
>             seen.insert(node);
>         }
>         return false;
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
>     if slow == fast: return true
> return false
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
>     bool hasCycle(ListNode* head) {
>         ListNode *slow = head, *fast = head;
>         while (fast && fast->next) {
>             slow = slow->next;
>             fast = fast->next->next;  // Floyd's tortoise and hare
>             if (slow == fast) return true;
>         }
>         return false;
>     }
> };
> ```

---
[[021-3-sum|← Prev]] · [[00-index|All Problems]] · [[023-implement-min-stack|Next →]]
