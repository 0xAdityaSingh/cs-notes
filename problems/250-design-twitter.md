---
number: 250
title: "Design Twitter"
difficulty: Core
topics: [Heaps, Design, Hashing]
tags: [dsa, heaps, design, hashing]
status: todo
---
# Design Twitter

<span class="badge core">Core</span> <span class="badge topic">Heaps</span> <span class="badge topic">Design</span> <span class="badge topic">Hashing</span>

> [!abstract] Problem
> Design a simplified Twitter:
> - `postTweet(userId, tweetId)`: user posts a new tweet (each `tweetId` is unique).
> - `getNewsFeed(userId)`: return the IDs of the **10 most recent** tweets posted by the user or anyone they follow, newest first.
> - `follow(followerId, followeeId)` / `unfollow(followerId, followeeId)`.
>
> A user always sees their own tweets; following yourself has no extra effect.

## Examples

> [!example] Example 1
> **Input:** `postTweet(1, 5)`, `getNewsFeed(1)`, `follow(1, 2)`, `postTweet(2, 6)`, `getNewsFeed(1)`, `unfollow(1, 2)`, `getNewsFeed(1)`
> **Output:** `[5]`, `[6, 5]`, `[5]`
> **Explanation:** After following user 2, their newer tweet 6 comes first; after unfollowing it disappears.

> [!example] Example 2
> **Input:** `getNewsFeed(7)`
> **Output:** `[]`
> **Explanation:** A user with no tweets and no followees has an empty feed.

> [!example] Example 3
> **Input:** User 1 posts 11 tweets `1…11`, then `getNewsFeed(1)`
> **Output:** `[11, 10, …, 2]`
> **Explanation:** Only the 10 most recent are returned.

## Constraints

- `1 <= userId, followerId, followeeId <= 500`
- `0 <= tweetId <= 10^4`
- At most `3 * 10^4` calls in total.

## Hints

> [!tip]- Hint 1
> Give every tweet a global, increasing timestamp. A feed is then the 10 largest timestamps among the user's and followees' tweets.

> [!tip]- Hint 2
> Each user's tweet list is already sorted by time, so it's a **merge of k sorted lists**: put the newest tweet of each relevant user in a max-heap and pop 10 times, pushing that user's next-newest tweet each time.

## Brute Force

> [!note]- Pseudo Code
> ```
> tweets = list of (time, userId, tweetId)
> getNewsFeed(u):
>     relevant = all tweets whose userId is u or someone u follows
>     sort relevant by time descending
>     return the first 10 tweetIds
> ```

> [!info] Complexity
> **Time:** `getNewsFeed O(T log T) for T total tweets` · **Space:** `O(T + F)`

> [!warning]- C++ Code
> ```cpp
> class Twitter {
>     int time = 0;
>     vector<array<int, 3>> tweets;               // {time, userId, tweetId}
>     unordered_map<int, unordered_set<int>> follows;
> public:
>     void postTweet(int userId, int tweetId) { tweets.push_back({time++, userId, tweetId}); }
>     vector<int> getNewsFeed(int userId) {
>         vector<array<int, 3>> mine;
>         for (auto& t : tweets)                  // scans every tweet ever posted
>             if (t[1] == userId || follows[userId].count(t[1])) mine.push_back(t);
>         sort(mine.rbegin(), mine.rend());
>         vector<int> feed;
>         for (int i = 0; i < (int)mine.size() && i < 10; i++) feed.push_back(mine[i][2]);
>         return feed;
>     }
>     void follow(int a, int b) { if (a != b) follows[a].insert(b); }
>     void unfollow(int a, int b) { follows[a].erase(b); }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> posts[u] = list of (time, tweetId) in posting order
> getNewsFeed(u):
>     heap = max-heap by time
>     for each v in {u} ∪ follows[u] with posts:
>         push (newest tweet of v, v, index)
>     repeat up to 10 times while heap not empty:
>         pop the newest; add its tweetId to feed
>         if that user has an older tweet: push it
>     return feed
> ```

> [!info] Complexity
> **Time:** `getNewsFeed O(F + 10 log F) for F followees` · **Space:** `O(T + F)`

> [!success]- C++ Code
> ```cpp
> class Twitter {
>     int time = 0;
>     unordered_map<int, vector<pair<int, int>>> posts;   // user -> {time, tweetId}, oldest first
>     unordered_map<int, unordered_set<int>> follows;
> public:
>     void postTweet(int userId, int tweetId) { posts[userId].push_back({time++, tweetId}); }
>     vector<int> getNewsFeed(int userId) {
>         priority_queue<array<int, 3>> heap;              // {time, user, index into posts[user]}
>         auto add = [&](int u) {
>             auto it = posts.find(u);
>             if (it != posts.end() && !it->second.empty()) {
>                 int i = it->second.size() - 1;
>                 heap.push({it->second[i].first, u, i});
>             }
>         };
>         add(userId);
>         for (int v : follows[userId]) add(v);
>         vector<int> feed;
>         while (!heap.empty() && feed.size() < 10) {
>             auto [t, u, i] = heap.top(); heap.pop();
>             feed.push_back(posts[u][i].second);
>             if (i > 0) heap.push({posts[u][i - 1].first, u, i - 1});  // that user's next-newest tweet
>         }
>         return feed;
>     }
>     void follow(int a, int b) { if (a != b) follows[a].insert(b); }
>     void unfollow(int a, int b) { follows[a].erase(b); }
> };
> ```

---
[[249-triangle|← Prev]] · [[00-index|All Problems]] · [[251-inorder-successor-in-bst|Next →]]
