---
number: 342
title: "Count Number of Nice Subarrays"
difficulty: Pro
topics: [Arrays, Sliding Window, Hashing]
tags: [dsa, arrays, sliding-window, hashing]
status: todo
---
# Count Number of Nice Subarrays

<span class="badge pro">Pro</span> <span class="badge topic">Arrays</span> <span class="badge topic">Sliding Window</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `k`, a contiguous subarray is **nice** if it contains **exactly `k` odd numbers**. Return the number of nice subarrays.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 2, 1, 1]`, `k = 3`
> **Output:** `2`
> **Explanation:** `[1, 1, 2, 1]` and `[1, 2, 1, 1]`.

> [!example] Example 2
> **Input:** `nums = [2, 4, 6]`, `k = 1`
> **Output:** `0`
> **Explanation:** There are no odd numbers at all.

> [!example] Example 3
> **Input:** `nums = [2, 2, 2, 1, 2, 2, 1, 2, 2, 2]`, `k = 2`
> **Output:** `16`
> **Explanation:** 4 choices of start (3 leading evens + none) × 4 choices of end.

## Constraints

- `1 <= nums.length <= 5 * 10^4`
- `1 <= nums[i] <= 10^5`
- `1 <= k <= nums.length`

## Hints

> [!tip]- Hint 1
> Replace every number with `1` if odd and `0` if even. Now you need subarrays whose **sum is exactly `k`**.

> [!tip]- Hint 2
> Count prefix sums in a hash map: for each prefix sum `p`, add how many earlier prefixes equal `p - k`. (Or compute `atMost(k) - atMost(k - 1)` with a sliding window.)

## Brute Force

> [!note]- Pseudo Code
> ```
> count = 0
> for i from 0 to n-1:
>     odds = 0
>     for j from i to n-1:
>         odds += nums[j] is odd
>         if odds == k: count += 1
>         if odds > k: break
> return count
> ```

> [!info] Complexity
> **Time:** `O(n²)` · **Space:** `O(1)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     int numberOfSubarrays(vector<int>& nums, int k) {
>         int n = nums.size(), count = 0;
>         for (int i = 0; i < n; i++) {
>             int odds = 0;
>             for (int j = i; j < n; j++) {
>                 odds += nums[j] % 2;
>                 if (odds == k) count++;
>                 else if (odds > k) break;  // only grows from here
>             }
>         }
>         return count;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> seen = map {0: 1}            // prefix odd-count -> how many times seen
> odds = 0, count = 0
> for x in nums:
>     odds += x is odd
>     count += seen[odds - k]
>     seen[odds] += 1
> return count
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     int numberOfSubarrays(vector<int>& nums, int k) {
>         vector<int> seen(nums.size() + 1, 0);  // prefix odd counts range over 0..n
>         seen[0] = 1;
>         int odds = 0, count = 0;
>         for (int x : nums) {
>             odds += x % 2;
>             if (odds >= k) count += seen[odds - k];  // earlier prefixes that leave exactly k odds
>             seen[odds]++;
>         }
>         return count;
>     }
> };
> ```

---
[[341-largest-odd-number-in-a-string|← Prev]] · [[00-index|All Problems]] · [[343-minimum-cost-to-cut-the-stick|Next →]]
