---
number: 320
title: "Dot Product of Two Sparse Vectors"
difficulty: Core
topics: [Arrays, Two Pointers, Design]
tags: [dsa, arrays, two-pointers, design]
status: todo
---
# Dot Product of Two Sparse Vectors

<span class="badge core">Core</span> <span class="badge topic">Arrays</span> <span class="badge topic">Two Pointers</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Implement a class `SparseVector` for vectors where **most entries are zero**:
> - `SparseVector(nums)`: build the vector from `nums`.
> - `dotProduct(vec)`: return the dot product of this vector and `vec` (both have the same length).
>
> Store the vectors so that the dot product does work proportional to the **non-zero** entries, not the full length.

## Examples

> [!example] Example 1
> **Input:** `nums1 = [1, 0, 0, 2, 3]`, `nums2 = [0, 3, 0, 4, 0]`
> **Output:** `8`
> **Explanation:** 1·0 + 0·3 + 0·0 + 2·4 + 3·0 = 8.

> [!example] Example 2
> **Input:** `nums1 = [0, 1, 0, 0, 0]`, `nums2 = [0, 0, 0, 0, 2]`
> **Output:** `0`
> **Explanation:** No index is non-zero in both.

> [!example] Example 3
> **Input:** `nums1 = [0, 1, 0, 0, 2, 0, 0]`, `nums2 = [1, 0, 0, 0, 3, 0, 4]`
> **Output:** `6`
> **Explanation:** Only index 4 overlaps: 2·3.

## Constraints

- `1 <= n <= 10^5`
- `0 <= nums[i] <= 100`

## Hints

> [!tip]- Hint 1
> Storing the full array works, but the dot product then touches every index, even the zeros.

> [!tip]- Hint 2
> Store only `(index, value)` pairs, sorted by index. The dot product is a **two-pointer merge**: advance whichever pointer has the smaller index, and multiply when the indices match.

## Brute Force

> [!note]- Pseudo Code
> ```
> SparseVector(nums): keep nums as is
> dotProduct(other):
>     sum = 0
>     for i in 0..n-1: sum += nums[i] * other.nums[i]
>     return sum
> ```

> [!info] Complexity
> **Time:** `O(n) per dot product` · **Space:** `O(n)`

> [!warning]- C++ Code
> ```cpp
> class SparseVector {
> public:
>     vector<int> nums;
>     SparseVector(vector<int>& v) : nums(v) {}
>     int dotProduct(SparseVector& vec) {
>         int sum = 0;
>         for (size_t i = 0; i < nums.size(); i++) sum += nums[i] * vec.nums[i];  // touches every zero
>         return sum;
>     }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> SparseVector(nums): pairs = [(i, nums[i]) for every non-zero nums[i]]
> dotProduct(other):
>     i = 0, j = 0, sum = 0
>     while i < len(pairs) and j < len(other.pairs):
>         if indices equal: sum += product; i += 1; j += 1
>         else advance the pointer with the smaller index
>     return sum
> ```

> [!info] Complexity
> **Time:** `O(a + b) per dot product, a, b = non-zero counts` · **Space:** `O(a)`

> [!success]- C++ Code
> ```cpp
> class SparseVector {
> public:
>     vector<pair<int, int>> pairs;  // (index, value) for non-zero entries, sorted by index
>     SparseVector(vector<int>& v) {
>         for (int i = 0; i < (int)v.size(); i++)
>             if (v[i]) pairs.push_back({i, v[i]});
>     }
>     int dotProduct(SparseVector& vec) {
>         int sum = 0;
>         size_t i = 0, j = 0;
>         while (i < pairs.size() && j < vec.pairs.size()) {
>             if (pairs[i].first == vec.pairs[j].first) sum += pairs[i++].second * vec.pairs[j++].second;
>             else if (pairs[i].first < vec.pairs[j].first) i++;
>             else j++;
>         }
>         return sum;
>     }
> };
> ```

---
[[319-partition-to-k-equal-sum-subsets|← Prev]] · [[00-index|All Problems]] · [[321-frog-jump|Next →]]
