---
course: OOPs
kind: lesson
module: 5
module_name: "Advance Programming in OOPS"
order: 31
title: "File Handling"
difficulty: Core
tags: [oops, oops-module-5]
status: todo
---
# File Handling

<span class="badge core">Core</span> <span class="badge topic">OOPs</span> <span class="badge topic">Module 5: Advance Programming in OOPS</span>

> [!abstract] Concept
> **File handling** means creating, writing, reading and deleting files from a program. Because files are an OS resource, the key OOP concern is **always closing them**, even when something fails.
>
> Java offers the classic `java.io` streams (`FileReader`, `BufferedWriter`) and the newer `java.nio.file` API (`Path`, `Files`). Cleanup is done with **try-with-resources**. C++ uses `<fstream>` (`std::ifstream`, `std::ofstream`) and `<filesystem>`, with cleanup done by **destructors** (RAII).

## Key Points

- **Character streams** (`Reader`/`Writer`) handle text; **byte streams** (`InputStream`/`OutputStream`) handle binary data.
- Wrap streams in **buffered** versions (`BufferedReader`, `BufferedWriter`) to avoid a system call per character.
- `java.nio.file.Files` has one-liners: `readAllLines`, `writeString`, `lines` (lazy stream), `exists`, `delete`, `createTempFile`.
- Most Java I/O methods throw the **checked** `IOException`; catch it or declare it.
- **try-with-resources:** anything `AutoCloseable` declared in `try (...)` is closed automatically, in reverse order.
- C++: streams close in their destructor; check `if (!stream)` for open failures; `std::getline` reads line by line; `std::filesystem` handles paths and deletion.

## Example

Write three lines to a temporary file, read them back, count matches, then delete the file.

**Java**

```java
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        try {
            Path file = Files.createTempFile("fruits", ".txt");
            List<String> fruits = List.of("apple", "banana", "cherry");

            // try-with-resources closes the writer even if an exception is thrown
            try (BufferedWriter out = Files.newBufferedWriter(file)) {
                for (String f : fruits) {
                    out.write(f);
                    out.newLine();
                }
            }
            System.out.println("wrote " + fruits.size() + " lines");

            int lineNo = 0, matches = 0;
            try (BufferedReader in = Files.newBufferedReader(file)) {
                String line;
                while ((line = in.readLine()) != null) {
                    System.out.println("line " + (++lineNo) + ": " + line);
                    if (line.contains("an")) matches++;
                }
            }
            System.out.println("lines containing 'an': " + matches);
            System.out.println("deleted: " + Files.deleteIfExists(file));
        } catch (IOException e) {
            System.out.println("I/O error: " + e.getMessage());
        }
    }
}
```

**C++**

```cpp
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

namespace fs = std::filesystem;

int main() {
    fs::path file = fs::temp_directory_path() / "fruits_demo.txt";
    std::vector<std::string> fruits = {"apple", "banana", "cherry"};

    {   // RAII: the stream is closed when it goes out of scope
        std::ofstream out(file);
        if (!out) { std::cout << "I/O error: cannot open for writing\n"; return 1; }
        for (const auto& f : fruits) out << f << '\n';
    }
    std::cout << "wrote " << fruits.size() << " lines\n";

    int lineNo = 0, matches = 0;
    {
        std::ifstream in(file);
        std::string line;
        while (std::getline(in, line)) {
            std::cout << "line " << ++lineNo << ": " << line << "\n";
            if (line.find("an") != std::string::npos) matches++;
        }
    }
    std::cout << "lines containing 'an': " << matches << "\n";
    std::cout << std::boolalpha << "deleted: " << fs::remove(file) << "\n";
}
```

Output (both):
```text
wrote 3 lines
line 1: apple
line 2: banana
line 3: cherry
lines containing 'an': 1
deleted: true
```

## Interview Questions

> [!question]- Why use try-with-resources?
> It guarantees `close()` is called on every resource declared in the try header, whether the block finishes normally or throws, in reverse order of creation. It also records exceptions thrown by `close()` as suppressed exceptions instead of hiding the original one. Before Java 7 this needed verbose nested finally blocks.

> [!question]- Byte streams vs character streams?
> Byte streams (`InputStream`, `OutputStream`) move raw bytes and suit binary files like images. Character streams (`Reader`, `Writer`) decode bytes into characters using a charset (UTF-8 by default in `Files` methods), which is right for text.

> [!question]- Why buffer file I/O?
> Each unbuffered read or write can become a separate system call, which is slow. A buffered stream reads or writes large chunks into memory and serves small requests from that buffer, cutting system calls dramatically.

---
[[oops-030-generics|← Prev]] · [[00-oops-index|OOPs]] · [[oops-032-design-principles|Next →]]
