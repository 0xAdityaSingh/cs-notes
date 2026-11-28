---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 48
title: "Logging Framework (Design)"
difficulty: Core
tags: [lld, lld-module-11]
status: todo
---
# Logging Framework (Design)

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> Design a **logging framework** (like Log4j or spdlog) that applications use to record messages. Each message has a **level** (DEBUG, INFO, WARN, ERROR, FATAL). The framework filters by level, formats each message, and sends it to one or more **destinations** (console, file, database), each with its own minimum level and format. Many threads log at the same time.

## Key Points

- **Functional:** log at 5 levels, global minimum level, multiple appenders (console, file, ...), per-appender level and formatter, add/remove appenders at runtime.
- **Non-functional:** thread-safe (lines never interleave), cheap when a level is disabled, easy to add new destinations and formats, optionally asynchronous.
- **Core entities:** `Logger`, `LogLevel`, `LogMessage` (level, text, timestamp, thread id), `LogAppender` (interface), `ConsoleAppender`, `FileAppender`, `LogFormatter` (interface), `PlainFormatter`, `JsonFormatter`, `LoggerConfig`.
- Filtering happens twice: the logger drops messages below the global level early, then each appender applies its own threshold.
- Formatting is separate from output, so any appender can use any format.
- Ask: synchronous or async? log rotation? structured (JSON) logs? per-module loggers?

## Example

**Class diagram**

```mermaid
classDiagram
    class LogLevel {
        <<enumeration>>
        DEBUG
        INFO
        WARN
        ERROR
        FATAL
    }
    class Logger {
        <<singleton>>
        -LogLevel minLevel
        -List~LogAppender~ appenders
        +getInstance() Logger
        +log(LogLevel level, String text)
        +debug(String text)
        +info(String text)
        +error(String text)
        +addAppender(LogAppender a)
        +setLevel(LogLevel level)
    }
    class LogMessage {
        -LogLevel level
        -String text
        -DateTime timestamp
        -String threadId
    }
    class LogAppender {
        <<interface>>
        +append(LogMessage m)
    }
    class ConsoleAppender
    class FileAppender {
        -String path
    }
    class DatabaseAppender
    class LogFormatter {
        <<interface>>
        +format(LogMessage m) String
    }
    class PlainFormatter
    class JsonFormatter

    Logger "1" o-- "many" LogAppender
    Logger ..> LogMessage : creates
    LogAppender <|.. ConsoleAppender
    LogAppender <|.. FileAppender
    LogAppender <|.. DatabaseAppender
    LogAppender --> LogFormatter : uses
    LogFormatter <|.. PlainFormatter
    LogFormatter <|.. JsonFormatter
    LogMessage --> LogLevel
```

**Main flow: one log call**

```mermaid
sequenceDiagram
    participant App
    participant Log as Logger
    participant A as LogAppender
    participant F as LogFormatter
    App->>Log: error("payment failed")
    Log->>Log: level below global minimum? drop it
    Log->>Log: build LogMessage with time and thread
    loop every appender
        Log->>A: append(message)
        A->>A: below this appender's level? skip
        A->>F: format(message)
        F-->>A: formatted line
        A->>A: write to console / file / DB
    end
```

**Design patterns used**
- [[lld-011-singleton-design-pattern|Singleton]]: one `Logger` configured once and used everywhere.
- [[lld-025-strategy-pattern|Strategy]]: `LogFormatter` implementations (plain, JSON) plug into any appender.
- [[lld-024-observer-pattern|Observer]]: appenders subscribe to the logger and each receives every message.
- [[lld-029-chain-of-responsibility|Chain of Responsibility]]: an alternative design passes the message along a chain of level handlers (DEBUG → INFO → ... ), each deciding whether to handle it.

## Interview Questions

> [!question]- How do you make the logger thread-safe?
> Serialise writes: a mutex around the appender loop (or per appender) so lines never interleave. For high throughput, make logging asynchronous: threads push messages into a concurrent queue and one background thread drains it to the appenders.

> [!question]- Why separate formatters from appenders?
> They vary independently: any destination may want any format. Keeping formatting in its own strategy avoids an explosion of classes like JsonFileAppender, PlainFileAppender, JsonConsoleAppender.

> [!question]- How do you keep disabled log levels cheap?
> Check the level before doing any work, so the message isn't built or formatted. Macros or lazy arguments (lambdas) avoid even constructing the string when the level is off.

---
[[lld-047-parking-lot-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-049-logging-framework-code|Next →]]
