---
number: 242
title: "Design In-Memory File System"
difficulty: Pro
topics: [Tries, Design]
tags: [dsa, tries, design]
status: todo
---
# Design In-Memory File System

<span class="badge pro">Pro</span> <span class="badge topic">Tries</span> <span class="badge topic">Design</span>

> [!abstract] Problem
> Design an in-memory file system with these operations (paths are absolute and start with `/`):
> - `ls(path)`: if `path` is a **file**, return a list containing just its name. If it's a **directory**, return the names of its files and subdirectories in **lexicographic order**.
> - `mkdir(path)`: create the directory, including any missing parent directories.
> - `addContentToFile(filePath, content)`: create the file if needed (with its parent directories) and **append** `content` to it.
> - `readContentFromFile(filePath)`: return the file's content.

## Examples

> [!example] Example 1
> **Input:** `ls("/")`, `mkdir("/a/b/c")`, `addContentToFile("/a/b/c/d", "hello")`, `ls("/")`, `readContentFromFile("/a/b/c/d")`
> **Output:** `[], ["a"], "hello"`
> **Explanation:** `mkdir` creates `a`, `a/b` and `a/b/c`; the file `d` lives in `c`.

> [!example] Example 2
> **Input:** then `ls("/a/b/c/d")`
> **Output:** `["d"]`
> **Explanation:** `ls` on a file returns just its name.

> [!example] Example 3
> **Input:** then `addContentToFile("/a/b/c/d", " world")`, `mkdir("/a/z")`, `readContentFromFile("/a/b/c/d")`, `ls("/a")`
> **Output:** `"hello world", ["b", "z"]`
> **Explanation:** Content is appended; `ls` lists `a`'s entries in sorted order.

## Constraints

- `1 <= path.length, filePath.length <= 100`
- Names contain lowercase letters only.
- A file and a directory never share a path.
- At most `300` calls in total.

## Hints

> [!tip]- Hint 1
> Storing every full path in a map works, but `ls` then has to scan everything to find a directory's direct children.

> [!tip]- Hint 2
> Model the paths as a **trie**: one node per directory or file, with children kept in a sorted map. Every operation walks the path components once.

## Brute Force

> [!note]- Pseudo Code
> ```
> dirs = set of full directory paths, starting with "/"
> files = map full file path -> content
> mkdir(p): add p and every parent prefix of p to dirs
> addContentToFile(p, c): mkdir(parent of p); files[p] += c
> readContentFromFile(p): return files[p]
> ls(p):
>     if p in files: return [last name of p]
>     names = every dir or file whose parent is p, keep only the last name
>     return sorted names
> ```

> [!info] Complexity
> **Time:** `ls O(total entries · path length), others O(path length²)` · **Space:** `O(total path length)`

> [!warning]- C++ Code
> ```cpp
> class FileSystem {
>     set<string> dirs = {"/"};
>     map<string, string> files;
>     static string parentOf(const string& p) { size_t k = p.rfind('/'); return k == 0 ? "/" : p.substr(0, k); }
>     static string nameOf(const string& p) { return p.substr(p.rfind('/') + 1); }
> public:
>     vector<string> ls(string path) {
>         if (files.count(path)) return {nameOf(path)};
>         vector<string> names;
>         for (auto& d : dirs) if (d != "/" && parentOf(d) == path) names.push_back(nameOf(d));  // full scan
>         for (auto& [f, c] : files) if (parentOf(f) == path) names.push_back(nameOf(f));
>         sort(names.begin(), names.end());
>         return names;
>     }
>     void mkdir(string path) {
>         for (string p = path; p != "/"; p = parentOf(p)) dirs.insert(p);
>     }
>     void addContentToFile(string filePath, string content) {
>         if (parentOf(filePath) != "/") mkdir(parentOf(filePath));
>         files[filePath] += content;
>     }
>     string readContentFromFile(string filePath) { return files[filePath]; }
> };
> ```

## Optimal

> [!note]- Pseudo Code
> ```
> node: children = sorted map name -> node, isFile, content
> walk(path, create): split path on '/', follow (or create) each child from root
> ls(p): n = walk(p); return n.isFile ? [last name] : keys of n.children
> mkdir(p): walk(p, create = true)
> addContentToFile(p, c): n = walk(p, create = true); n.isFile = true; n.content += c
> readContentFromFile(p): return walk(p).content
> ```

> [!info] Complexity
> **Time:** `O(path length) per call (+ k for ls output)` · **Space:** `O(total path length)`

> [!success]- C++ Code
> ```cpp
> class FileSystem {
>     struct Entry {
>         map<string, Entry*> children;  // sorted: ls needs no extra sort
>         bool isFile = false;
>         string content;
>     };
>     Entry* root = new Entry();
>     Entry* walk(const string& path) {
>         Entry* cur = root;
>         stringstream ss(path);
>         string part;
>         while (getline(ss, part, '/')) {
>             if (part.empty()) continue;
>             Entry*& next = cur->children[part];
>             if (!next) next = new Entry();
>             cur = next;
>         }
>         return cur;
>     }
> public:
>     vector<string> ls(string path) {
>         Entry* e = walk(path);
>         if (e->isFile) return {path.substr(path.rfind('/') + 1)};
>         vector<string> names;
>         for (auto& [name, child] : e->children) names.push_back(name);
>         return names;
>     }
>     void mkdir(string path) { walk(path); }
>     void addContentToFile(string filePath, string content) {
>         Entry* e = walk(filePath);
>         e->isFile = true;
>         e->content += content;
>     }
>     string readContentFromFile(string filePath) { return walk(filePath)->content; }
> };
> ```

---
[[241-kth-element-of-2-sorted-arrays|← Prev]] · [[00-index|All Problems]] · [[243-valid-parenthesis-checker|Next →]]
