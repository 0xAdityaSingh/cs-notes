---
number: 198
title: "Check if a Linked List is a Palindrome"
difficulty: Core
topics: [Linked List, Two Pointers]
tags: [dsa, linked-list, two-pointers]
status: todo
---
# Check if a Linked List is a Palindrome

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Two Pointers</span>

> [!abstract] Problem
> Given the `head` of a singly linked list, return `true` if its values read the same **forwards and backwards**.

## Examples

> [!example] Example 1
> **Input:** `head = 1 -> 2 -> 2 -> 1`
> **Output:** `true`

> [!example] Example 2
> **Input:** `head = 1 -> 2`
> **Output:** `false`

> [!example] Example 3
> **Input:** `head = 1 -> 2 -> 3 -> 2 -> 1`
> **Output:** `true`
> **Explanation:** Odd length: the middle node pairs with itself.

## Constraints

- `1 <= number of nodes <= 10^5`
- `0 <= Node.val <= 9`

## Hints

> [!tip]- Hint 1
> Copy the values into an array and compare it with two pointers.

> [!tip]- Hint 2
> Find the middle with slow/fast pointers, **reverse the second half**, compare it with the first half, then reverse it back.

## Brute Force

> [!note]- Pseudo Code
> ```
> vals = all node values in order
> i = 0, j = len - 1
> while i < j:
>     if vals[i] != vals[j]: return false
>     i += 1, j -= 1
> return true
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
>     bool isPalindrome(ListNode* head) {
>         vector<int> vals;
>         for (ListNode* p = head; p; p = p->next) vals.push_back(p->val);
>         for (int i = 0, j = (int)vals.size() - 1; i < j; i++, j--)
>             if (vals[i] != vals[j]) return false;
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> slow = head, fast = head
> while fast.next and fast.next.next: slow = slow.next, fast = fast.next.next
> second = reverse(slow.next)
> compare head... with second...; remember the result
> slow.next = reverse(second)     // restore the list
> return result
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
>     ListNode* reverse(ListNode* h) {
>         ListNode* prev = nullptr;
>         while (h) { ListNode* nx = h->next; h->next = prev; prev = h; h = nx; }
>         return prev;
>     }
> public:
>     bool isPalindrome(ListNode* head) {
>         ListNode *slow = head, *fast = head;
>         while (fast->next && fast->next->next) { slow = slow->next; fast = fast->next->next; }
>         ListNode* second = reverse(slow->next);  // reversed second half
>         bool ok = true;
>         for (ListNode *a = head, *b = second; b; a = a->next, b = b->next)
>             if (a->val != b->val) { ok = false; break; }
>         slow->next = reverse(second);  // put the list back
>         return ok;
>     }
> };
> ```

---
[[197-matrix-chain-multiplication|← Prev]] · [[00-index|All Problems]] · [[199-super-egg-drop|Next →]]
