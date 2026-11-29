---
number: 98
title: "Top K Frequent Elements"
difficulty: Core
topics: [Heaps, Hashing]
tags: [dsa, heaps, hashing]
status: todo
---
# Top K Frequent Elements

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Given an integer array `nums` and an integer `k`, return the `k` **most frequent** elements, in any order.
> - The answer is guaranteed to be unique.

## Examples

> [!example] Example 1
> **Input:** `nums = [1, 1, 1, 2, 2, 3]`, `k = 2`
> **Output:** `[1, 2]`
> **Explanation:** `1` appears 3 times, `2` twice.

> [!example] Example 2
> **Input:** `nums = [4, 4, 5, 5, 5, 6]`, `k = 1`
> **Output:** `[5]`

> [!example] Example 3
> **Input:** `nums = [1]`, `k = 1`
> **Output:** `[1]`
> **Explanation:** Single element.

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `k` is between 1 and the number of distinct elements
- The answer is unique.

## Hints

> [!tip]- Hint 1
> Count frequencies with a hash map first. Sorting the distinct values by count works but costs O(n log n).

> [!tip]- Hint 2
> A count can be at most `n`. Use **bucket sort**: `bucket[c]` holds the values seen exactly `c` times, then read buckets from high to low until you have `k` values.

## Brute Force

> [!note]- Pseudo Code
> ```
> count = frequency map of nums
> pairs = list of (value, count)
> sort pairs by count descending
> return the first k values
> ```

> [!info] Complexity
> **Time:** `O(n log n)` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> topKFrequent(vector<int>& nums, int k) {
>         unordered_map<int, int> count;
>         for (int x : nums) count[x]++;
>         vector<pair<int, int>> pairs(count.begin(), count.end());
>         sort(pairs.begin(), pairs.end(), [](auto& a, auto& b) { return a.second > b.second; });
>         vector<int> result;
>         for (int i = 0; i < k; i++) result.push_back(pairs[i].first);
>         return result;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> count = frequency map of nums
> bucket = n + 1 empty lists
> for (value, c) in count: bucket[c].append(value)
> result = []
> for c from n down to 1:
>     for value in bucket[c]:
>         result.append(value)
>         if result.size == k: return result
> ```

> [!info] Complexity
> **Time:** `O(n)` · **Space:** `O(n)`

> [!success]- C++ Code
> ```cpp
> class Solution {
> public:
>     vector<int> topKFrequent(vector<int>& nums, int k) {
>         unordered_map<int, int> count;
>         for (int x : nums) count[x]++;
>         vector<vector<int>> bucket(nums.size() + 1);  // bucket[c] = values seen exactly c times
>         for (auto& [value, c] : count) bucket[c].push_back(value);
>         vector<int> result;
>         for (int c = nums.size(); c >= 1 && (int)result.size() < k; c--)
>             for (int value : bucket[c]) {
>                 result.push_back(value);
>                 if ((int)result.size() == k) break;
>             }
>         return result;
>     }
> };
> ```

---
[[097-longest-consecutive-sequence-in-an-array|← Prev]] · [[00-index|All Problems]] · [[099-house-robber|Next →]]
