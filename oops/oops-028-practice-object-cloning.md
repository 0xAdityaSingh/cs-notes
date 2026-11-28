---
course: OOPs
kind: practice
module: 4
module_name: "Relationships and Object Behaviour"
order: 28
title: "Practice (Object Cloning)"
difficulty: Core
tags: [oops, oops-module-4, practice]
status: todo
---
# Practice (Object Cloning)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 4: Relationships and Object Behaviour</span>

> [!abstract] Problem
> A `Playlist` holds a list of mutable `Song` objects (each has a `title`). Implement a **deep copy** of `Playlist` using a **copy constructor**, so that changing a song title in the copy, or adding a song to it, never affects the original.
>
> Build a playlist with *Intro* and *Outro*, copy it, rename the copy's first song to *Intro (remix)*, add *Bonus* to the copy, then print both playlists.

## Expected Output

```text
original: Intro, Outro
copy: Intro (remix), Outro, Bonus
```

## Hints

> [!tip]- Hint 1
> Copying the list alone isn't enough: the new list would still point at the same `Song` objects. Each `Song` must be copied too.

> [!tip]- Hint 2
> In C++, store songs as `std::unique_ptr<Song>`: the compiler then refuses to copy the playlist for you, which forces you to write the deep copy constructor.

## Approach

> [!note]- Approach
> Give `Song` its own copy constructor. The `Playlist` copy constructor walks the other playlist's songs and adds a **new** `Song` copied from each one. In C++ also provide copy assignment (copy-and-swap) so the class follows the rule of three. Printing both playlists after editing the copy shows they're independent.

## Solution

> [!success]- Java
> ```java
> import java.util.ArrayList;
> import java.util.List;
>
> class Song {
>     String title;
>     Song(String title) { this.title = title; }
>     Song(Song other) { this.title = other.title; }       // copy constructor
> }
>
> class Playlist {
>     final List<Song> songs = new ArrayList<>();
>
>     Playlist() {}
>
>     Playlist(Playlist other) {                           // deep copy: new list AND new songs
>         for (Song s : other.songs) songs.add(new Song(s));
>     }
>
>     String describe() {
>         List<String> titles = new ArrayList<>();
>         for (Song s : songs) titles.add(s.title);
>         return String.join(", ", titles);
>     }
> }
>
> public class Main {
>     public static void main(String[] args) {
>         Playlist original = new Playlist();
>         original.songs.add(new Song("Intro"));
>         original.songs.add(new Song("Outro"));
>
>         Playlist copy = new Playlist(original);
>         copy.songs.get(0).title = "Intro (remix)";
>         copy.songs.add(new Song("Bonus"));
>
>         System.out.println("original: " + original.describe());
>         System.out.println("copy: " + copy.describe());
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <memory>
> #include <string>
> #include <utility>
> #include <vector>
>
> struct Song {
>     std::string title;
>     explicit Song(std::string t) : title(std::move(t)) {}
> };
>
> class Playlist {
> public:
>     std::vector<std::unique_ptr<Song>> songs;   // unique_ptr: no implicit copy, so we must write one
>
>     Playlist() = default;
>
>     Playlist(const Playlist& other) {             // deep copy constructor
>         for (const auto& s : other.songs) songs.push_back(std::make_unique<Song>(*s));
>     }
>
>     Playlist& operator=(Playlist other) {         // copy-and-swap assignment
>         songs.swap(other.songs);
>         return *this;
>     }
>
>     std::string describe() const {
>         std::string out;
>         for (size_t i = 0; i < songs.size(); i++) out += (i ? ", " : "") + songs[i]->title;
>         return out;
>     }
> };
>
> int main() {
>     Playlist original;
>     original.songs.push_back(std::make_unique<Song>("Intro"));
>     original.songs.push_back(std::make_unique<Song>("Outro"));
>
>     Playlist copy(original);
>     copy.songs[0]->title = "Intro (remix)";
>     copy.songs.push_back(std::make_unique<Song>("Bonus"));
>
>     std::cout << "original: " << original.describe() << "\n";
>     std::cout << "copy: " << copy.describe() << "\n";
> }
> ```

---
[[oops-027-object-cloning|← Prev]] · [[00-oops-index|OOPs]] · [[oops-029-exception-handling|Next →]]
