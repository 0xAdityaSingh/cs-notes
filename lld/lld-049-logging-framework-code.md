---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 49
title: "Logging Framework (Code)"
difficulty: Pro
tags: [lld, lld-module-11]
status: todo
---
# Logging Framework (Code)

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> This program implements the logging design: a **Singleton** `Logger` with a global minimum level, a list of **appenders** (console, file and an in-memory one for testing), and **formatter strategies** (plain and JSON). A mutex in `Logger::log` makes each message's fan-out to all appenders atomic, so lines from different threads never interleave.

## Key Points

- `LogLevel` is an ordered `enum class`, so filtering is a simple comparison.
- Each appender owns a `shared_ptr<LogFormatter>` and its own minimum level.
- `Logger::log` returns immediately when the level is below the global minimum: no message object is built.
- One mutex around the appender loop: simple and correct; the cost is that slow appenders (file, network) block callers. Async logging is the upgrade.
- `FileAppender` writes to a temporary file and flushes per line, so a crash doesn't lose recent logs.
- `main()` logs from 4 threads at once and checks that exactly the expected number of complete lines arrived.

## Example

```cpp
#include <cstdio>
#include <filesystem>
#include <fstream>
#include <functional>
#include <iostream>
#include <memory>
#include <mutex>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

enum class LogLevel { Debug, Info, Warn, Error, Fatal };

const char* levelName(LogLevel l) {
    switch (l) {
        case LogLevel::Debug: return "DEBUG";
        case LogLevel::Info:  return "INFO";
        case LogLevel::Warn:  return "WARN";
        case LogLevel::Error: return "ERROR";
        case LogLevel::Fatal: return "FATAL";
    }
    return "?";
}

struct LogMessage {
    LogLevel level;
    std::string text;
    std::string thread;
};

// Strategy: how a message becomes a line.
class LogFormatter {
public:
    virtual ~LogFormatter() = default;
    virtual std::string format(const LogMessage& m) const = 0;
};

class PlainFormatter : public LogFormatter {
public:
    std::string format(const LogMessage& m) const override {
        return std::string("[") + levelName(m.level) + "] [" + m.thread + "] " + m.text;
    }
};

class JsonFormatter : public LogFormatter {
public:
    std::string format(const LogMessage& m) const override {
        return std::string("{\"level\":\"") + levelName(m.level) + "\",\"thread\":\"" + m.thread +
               "\",\"msg\":\"" + m.text + "\"}";   // ponytail: no JSON escaping; add it if messages can contain quotes
    }
};

// Destination for messages; each has its own threshold and formatter.
class LogAppender {
public:
    LogAppender(LogLevel min, std::shared_ptr<LogFormatter> f) : min_(min), formatter_(std::move(f)) {}
    virtual ~LogAppender() = default;
    void append(const LogMessage& m) {
        if (m.level >= min_) write(formatter_->format(m));
    }
protected:
    virtual void write(const std::string& line) = 0;
private:
    LogLevel min_;
    std::shared_ptr<LogFormatter> formatter_;
};

class ConsoleAppender : public LogAppender {
public:
    using LogAppender::LogAppender;
protected:
    void write(const std::string& line) override { std::cout << line << "\n"; }
};

class FileAppender : public LogAppender {
public:
    FileAppender(const std::string& path, LogLevel min, std::shared_ptr<LogFormatter> f)
        : LogAppender(min, std::move(f)), out_(path, std::ios::app) {}
protected:
    void write(const std::string& line) override { out_ << line << std::endl; }  // flush per line
private:
    std::ofstream out_;
};

class MemoryAppender : public LogAppender {        // handy for tests
public:
    using LogAppender::LogAppender;
    std::vector<std::string> lines;
protected:
    void write(const std::string& line) override { lines.push_back(line); }
};

class Logger {
public:
    static Logger& instance() {
        static Logger logger;
        return logger;
    }
    Logger(const Logger&) = delete;
    Logger& operator=(const Logger&) = delete;

    void setLevel(LogLevel l) { std::lock_guard<std::mutex> lock(m_); min_ = l; }
    void addAppender(std::shared_ptr<LogAppender> a) { std::lock_guard<std::mutex> lock(m_); appenders_.push_back(std::move(a)); }

    void log(LogLevel level, const std::string& text) {
        std::lock_guard<std::mutex> lock(m_);     // one message reaches all appenders before the next
        if (level < min_) return;                  // cheap early exit
        std::ostringstream tid;
        tid << std::this_thread::get_id();
        LogMessage msg{level, text, tid.str()};
        for (auto& a : appenders_) a->append(msg);
    }
    void debug(const std::string& t) { log(LogLevel::Debug, t); }
    void info(const std::string& t)  { log(LogLevel::Info, t); }
    void warn(const std::string& t)  { log(LogLevel::Warn, t); }
    void error(const std::string& t) { log(LogLevel::Error, t); }

private:
    Logger() = default;
    std::mutex m_;
    LogLevel min_ = LogLevel::Info;
    std::vector<std::shared_ptr<LogAppender>> appenders_;
};

int main() {
    auto plain = std::make_shared<PlainFormatter>();
    auto json = std::make_shared<JsonFormatter>();
    std::string path = (std::filesystem::temp_directory_path() / "lld_logging_demo.log").string();
    std::remove(path.c_str());

    auto console = std::make_shared<ConsoleAppender>(LogLevel::Warn, plain);   // only WARN and above
    auto file = std::make_shared<FileAppender>(path, LogLevel::Debug, json);    // everything that passes the logger
    auto memory = std::make_shared<MemoryAppender>(LogLevel::Info, plain);

    Logger& log = Logger::instance();
    log.addAppender(console);
    log.addAppender(file);
    log.addAppender(memory);

    log.debug("cache warmed");        // dropped: below the global INFO level
    log.info("server started");       // file + memory
    log.warn("disk 85% full");        // console + file + memory
    log.error("payment failed");      // console + file + memory

    log.setLevel(LogLevel::Debug);
    log.debug("now visible");         // file only (console is WARN+, memory is INFO+)

    // 4 threads x 50 messages at the same time
    std::vector<std::thread> workers;
    for (int t = 0; t < 4; t++)
        workers.emplace_back([&log, t] {
            for (int i = 0; i < 50; i++) log.info("worker " + std::to_string(t) + " item " + std::to_string(i));
        });
    for (auto& w : workers) w.join();

    std::ifstream in(path);
    int fileLines = 0;
    for (std::string line; std::getline(in, line);) fileLines++;
    std::remove(path.c_str());

    bool wellFormed = true;                        // every memory line must be a complete message
    for (auto& l : memory->lines) wellFormed &= l.rfind("[INFO]", 0) == 0 || l.rfind("[WARN]", 0) == 0 || l.rfind("[ERROR]", 0) == 0;

    std::cout << "memory appender: " << memory->lines.size() << " lines, file appender: " << fileLines << " lines\n";
    bool ok = memory->lines.size() == 203 && fileLines == 204 && wellFormed;
    std::cout << (ok ? "all checks passed" : "CHECK FAILED") << "\n";
    return ok ? 0 : 1;
}
```

Console output:
```text
[WARN] [0x...] disk 85% full
[ERROR] [0x...] payment failed
memory appender: 203 lines, file appender: 204 lines
all checks passed
```
The memory appender gets INFO + WARN + ERROR + 200 worker lines = 203; the file also gets the late DEBUG line = 204.

## Interview Questions

> [!question]- How would you make logging asynchronous?
> Logger::log pushes the LogMessage into a bounded concurrent queue and returns; a background thread pops messages and calls the appenders. Decide what happens when the queue is full (block, drop oldest, drop DEBUG) and flush the queue on shutdown.

> [!question]- How would you add log rotation to FileAppender?
> Before each write, check the file size (or date). When it exceeds the limit, close the file, rename it (app.log → app.log.1, shifting older ones), and open a fresh app.log. Keep only the last N files.

> [!question]- How would you support per-module loggers like `getLogger("payments")`?
> Keep a registry of named loggers, each with its own level, that forward to shared appenders (and optionally to a parent logger, as Log4j's hierarchy does). The Singleton becomes a LoggerFactory holding the registry.

---
[[lld-048-logging-framework-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-050-traffic-signal-system-design|Next →]]
