---
number: 93
title: "Add Two Numbers in Linked List"
difficulty: Core
topics: [Linked List, Mathematics]
tags: [dsa, linked-list, mathematics]
status: todo
---
# Add Two Numbers in Linked List

<span class="badge core">Core</span> <span class="badge topic">Linked List</span> <span class="badge topic">Mathematics</span>

> [!abstract] Problem
> Two non-negative integers are stored as linked lists with digits in **reverse order** (the head is the ones digit). Return their **sum** as a linked list in the same format. Neither number has leading zeros except the number 0 itself.

## Examples

> [!example] Example 1
> **Input:** `l1 = 2 -> 4 -> 3`, `l2 = 5 -> 6 -> 4`
> **Output:** `7 -> 0 -> 8`
> **Explanation:** 342 + 465 = 807.

> [!example] Example 2
> **Input:** `l1 = 0`, `l2 = 0`
> **Output:** `0`

> [!example] Example 3
> **Input:** `l1 = 9 -> 9 -> 9 -> 9 -> 9 -> 9 -> 9`, `l2 = 9 -> 9 -> 9 -> 9`
> **Output:** `8 -> 9 -> 9 -> 9 -> 0 -> 0 -> 0 -> 1`
> **Explanation:** 9999999 + 9999 = 10009998; the final carry adds a new digit.

## Constraints

- `1 <= number of nodes in each list <= 100`
- `0 <= Node.val <= 9`

## Hints

> [!tip]- Hint 1
> Converting the lists to integers overflows for 100 digits. Copy the digits into arrays and add them like on paper instead.

> [!tip]- Hint 2
> Walk both lists at once with a `carry`: each output digit is `(a + b + carry) % 10`, and the new carry is `(a + b + carry) / 10`. Keep going while either list or the carry remains.

## Brute Force

> [!note]- Pseudo Code
> ```
> A = digits of l1, B = digits of l2      // copy into arrays
> sum = []; carry = 0
> for i from 0 to max(len A, len B) - 1:
>     s = A[i] + B[i] + carry (missing digits count as 0)
>     sum.append(s % 10); carry = s / 10
> if carry: sum.append(carry)
> build a new list from sum
> ```

> [!info] Complexity
> **Time:** `O(m + n)` · **Space:** `O(m + n) extra arrays`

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
>     ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
>         vector<int> a, b, sum;
>         for (; l1; l1 = l1->next) a.push_back(l1->val);  // copy digits out first
>         for (; l2; l2 = l2->next) b.push_back(l2->val);
>         int carry = 0;
>         for (size_t i = 0; i < max(a.size(), b.size()); i++) {
>             int s = (i < a.size() ? a[i] : 0) + (i < b.size() ? b[i] : 0) + carry;
>             sum.push_back(s % 10);
>             carry = s / 10;
>         }
>         if (carry) sum.push_back(carry);
>         ListNode dummy(0);
>         ListNode* t = &dummy;
>         for (int d : sum) t = t->next = new ListNode(d);
>         return dummy.next;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> dummy, tail = dummy, carry = 0
> while l1 or l2 or carry:
>     s = carry + (l1 ? l1.val : 0) + (l2 ? l2.val : 0)
>     tail.next = new node(s % 10); tail = tail.next
>     carry = s / 10
>     advance l1 and l2
> return dummy.next
> ```

> [!info] Complexity
> **Time:** `O(max(m, n))` · **Space:** `O(1) extra (besides the output)`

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
>     ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
>         ListNode dummy(0);
>         ListNode* tail = &dummy;
>         int carry = 0;
>         while (l1 || l2 || carry) {
>             int s = carry;
>             if (l1) { s += l1->val; l1 = l1->next; }
>             if (l2) { s += l2->val; l2 = l2->next; }
>             tail = tail->next = new ListNode(s % 10);
>             carry = s / 10;
>         }
>         return dummy.next;
>     }
> };
> ```

---
[[092-sudoku-solver|← Prev]] · [[00-index|All Problems]] · [[094-next-permutation|Next →]]
