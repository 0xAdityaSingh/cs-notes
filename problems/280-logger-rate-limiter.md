---
number: 280
title: "Logger Rate Limiter"
difficulty: Core
topics: [Hashing, Design]
tags: [dsa, hashing, design]
status: todo
---
# Logger Rate Limiter

<span class="badge core">Core</span> <span class="badge topic">Hashing</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design a logger that receives a stream of messages with timestamps (in seconds). Each **unique message** may be printed **at most once every 10 seconds**: if a message is printed at time `t`, the same message can't be printed again until time `t + 10`.
>
> Implement `bool shouldPrintMessage(int timestamp, string message)`, which returns `true` if the message should be printed now. Timestamps arrive in non-decreasing order.

## Examples

> [!example] Example 1
> **Input:** `(1, "foo")`, `(2, "bar")`, `(3, "foo")`, `(8, "bar")`, `(10, "foo")`, `(11, "foo")`
> **Output:** `true, true, false, false, false, true`
> **Explanation:** `foo` was printed at 1, so it's blocked until 11.

> [!example] Example 2
> **Input:** `(1, "a")`, `(11, "a")`, `(20, "a")`, `(21, "a")`
> **Output:** `true, true, false, true`
> **Explanation:** Each print starts a new 10-second window.

> [!example] Example 3
> **Input:** `(5, "x")`, `(5, "y")`, `(5, "x")`
> **Output:** `true, true, false`
> **Explanation:** Different messages don't block each other.

## Constraints

- `0 <= timestamp <= 10^9`
- Timestamps are non-decreasing.
- `1 <= message.length <= 30`
- At most `10^4` calls.

## Hints

> [!tip]- Hint 1
> You only need to know when each message was **last printed**. Searching the whole history for it works but slows down as the log grows.

> [!tip]- Hint 2
> Keep a hash map from message to the earliest time it may be printed again. A call is allowed if `timestamp >= next[message]`; then set `next[message] = timestamp + 10`.

## Brute Force

> [!note]- Pseudo Code
> ```
> history = list of (time, message) that were printed
> shouldPrint(t, m):
>     for (time, msg) in history from newest to oldest:
>         if msg == m:
>             if t - time < 10: return false
>             break
>     history.append((t, m))
>     return true
> ```

> [!info] Complexity
> **Time:** `O(n) per call (n = messages printed so far)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Logger {
>     vector<pair<int, string>> printed;
> public:
>     bool shouldPrintMessage(int timestamp, string message) {
>         for (int i = (int)printed.size() - 1; i >= 0; i--)  // newest first
>             if (printed[i].second == message) {
>                 if (timestamp - printed[i].first < 10) return false;
>                 break;
>             }
>         printed.push_back({timestamp, message});
>         return true;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> next = hash map message -> earliest allowed time
> shouldPrint(t, m):
>     if m in next and t < next[m]: return false
>     next[m] = t + 10
>     return true
> ```

> [!info] Complexity
> **Time:** `O(1) average per call` · **Space:** `O(number of distinct messages)`

> [!success]- C++ Code
> ```cpp
> class Logger {
>     unordered_map<string, int> nextAllowed;
> public:
>     bool shouldPrintMessage(int timestamp, string message) {
>         auto it = nextAllowed.find(message);
>         if (it != nextAllowed.end() && timestamp < it->second) return false;
>         nextAllowed[message] = timestamp + 10;
>         return true;
>     }
> };
> ```

---
[[279-first-and-last-occurrence|← Prev]] · [[00-index|All Problems]] · [[281-remove-k-digits|Next →]]
