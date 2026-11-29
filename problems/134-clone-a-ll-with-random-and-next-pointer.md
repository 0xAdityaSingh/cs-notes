---
number: 134
title: "Clone a LL with Random and Next Pointer"
difficulty: Pro
topics: [Linked List, Hashing]
tags: [dsa, linked-list, hashing]
status: todo
---
# Clone a LL with Random and Next Pointer

<span class="badge pro">Pro</span> <span class="badge topic">Linked List</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Each node of a linked list has a `next` pointer and a `random` pointer that can point to **any node in the list or `null`**. Return a **deep copy** of the list: brand-new nodes whose `next` and `random` pointers mirror the original's structure.
>
> ```cpp
> struct Link {
>     int val;
>     Link* next;
>     Link* random;
>     Link(int v) : val(v), next(nullptr), random(nullptr) {}
> };
> ```

## Examples

> [!example] Example 1
> **Input:** `[[7,null],[13,0],[11,4],[10,2],[1,0]]` (each entry is `[val, random index]`)
> **Output:** `[[7,null],[13,0],[11,4],[10,2],[1,0]]`
> **Explanation:** Same values and random links, but new nodes.

> [!example] Example 2
> **Input:** `[[1,1],[2,1]]`
> **Output:** `[[1,1],[2,1]]`
> **Explanation:** Both random pointers point to the second node.

> [!example] Example 3
> **Input:** `[]`
> **Output:** `[]`
> **Explanation:** An empty list copies to an empty list.

## Constraints

- `0 <= n <= 1000`
- `-10^4 <= Node.val <= 10^4`
- `random` is `null` or points to a node in the list.

## Hints

> [!tip]- Hint 1
> The `random` target may not have been copied yet when you reach a node. A map from **original node → copy** solves it in two passes.

> [!tip]- Hint 2
> To avoid the map, weave each copy **right after its original** (`A → A' → B → B'`). Then `copy.random = original.random->next`. Finally unweave the two lists.

## Brute Force

> [!note]- Pseudo Code
> ```
> copy = empty map original -> clone
> for node in list: copy[node] = new Link(node.val)
> for node in list:
>     copy[node].next = copy[node.next]
>     copy[node].random = copy[node.random]
> return copy[head]
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n) map`

> [!warning]- C++ Code
> ```cpp
> struct Link {
>     int val;
>     Link* next;
>     Link* random;
>     Link(int v) : val(v), next(nullptr), random(nullptr) {}
> };
>
> class Solution {
> public:
>     Link* copyRandomList(Link* head) {
>         unordered_map<Link*, Link*> copy;
>         copy[nullptr] = nullptr;
>         for (Link* p = head; p; p = p->next) copy[p] = new Link(p->val);
>         for (Link* p = head; p; p = p->next) {
>             copy[p]->next = copy[p->next];
>             copy[p]->random = copy[p->random];  // target already exists in the map
>         }
>         return copy[head];
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> 1. for each node A: insert A' = new Link(A.val) between A and A.next
> 2. for each original A: if A.random: A'.random = A.random.next
> 3. separate: restore A.next = A'.next, and A'.next = A'.next.next
> return the first copy
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(1) extra (besides the copy)`

> [!success]- C++ Code
> ```cpp
> struct Link {
>     int val;
>     Link* next;
>     Link* random;
>     Link(int v) : val(v), next(nullptr), random(nullptr) {}
> };
>
> class Solution {
> public:
>     Link* copyRandomList(Link* head) {
>         if (!head) return nullptr;
>         for (Link* p = head; p; p = p->next->next) {  // A -> A' -> B -> B'
>             Link* c = new Link(p->val);
>             c->next = p->next;
>             p->next = c;
>         }
>         for (Link* p = head; p; p = p->next->next)
>             if (p->random) p->next->random = p->random->next;  // copy of the random target
>         Link* copyHead = head->next;
>         for (Link* p = head; p; p = p->next) {             // unweave
>             Link* c = p->next;
>             p->next = c->next;
>             c->next = c->next ? c->next->next : nullptr;
>         }
>         return copyHead;
>     }
> };
> ```

---
[[133-n-meetings-in-one-room|← Prev]] · [[00-index|All Problems]] · [[135-rod-cutting-problem|Next →]]
