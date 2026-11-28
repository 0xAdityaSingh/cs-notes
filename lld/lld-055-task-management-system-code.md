---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 55
title: "Task Management System Code"
difficulty: Pro
tags: [lld, lld-module-11]
status: todo
---
# Task Management System Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> The code implements the [[lld-054-task-management-system-design|task management design]]: a `TaskManager` service stores tasks in a map, validates **status transitions**, runs **filter strategies** for search, and publishes events to **observers** (a console notifier stands in for email). Filters can be combined with an `AndFilter`.

## Key Points

- Tasks are stored in a `map<int, Task>` keyed by an auto-incremented ID.
- Allowed status transitions are a small table, so invalid moves (Done → In Progress) are rejected in one place.
- Filters are `std::function<bool(const Task&)>` wrapped in small factory functions; `allOf` composes them (the Strategy pattern without class boilerplate).
- Observers are interfaces held by `shared_ptr`; each event calls every observer.
- Every change appends to an activity log for history and auditing.
- A mutex guards the manager so concurrent API calls stay consistent.

## Example

```cpp
#include <functional>
#include <iostream>
#include <map>
#include <memory>
#include <mutex>
#include <set>
#include <string>
#include <vector>
using namespace std;

enum class Status { TODO, IN_PROGRESS, DONE };
enum class Priority { LOW, MEDIUM, HIGH };
const char* name(Status s) { return s == Status::TODO ? "TODO" : s == Status::IN_PROGRESS ? "IN_PROGRESS" : "DONE"; }

struct User { int id; string name; };

struct Task {
    int id;
    string title;
    Priority priority;
    int dueDay;
    Status status = Status::TODO;
    const User* assignee = nullptr;
};

class TaskObserver {
public:
    virtual ~TaskObserver() = default;
    virtual void onEvent(const Task& t, const string& event) = 0;
};

class ConsoleNotifier : public TaskObserver {
public:
    void onEvent(const Task& t, const string& event) override {
        if (t.assignee) cout << "  notify " << t.assignee->name << ": task #" << t.id << " " << event << "\n";
    }
};

using Filter = function<bool(const Task&)>;
Filter byAssignee(int userId) { return [=](const Task& t) { return t.assignee && t.assignee->id == userId; }; }
Filter byStatus(Status s) { return [=](const Task& t) { return t.status == s; }; }
Filter byPriority(Priority p) { return [=](const Task& t) { return t.priority == p; }; }
Filter allOf(vector<Filter> fs) {
    return [=](const Task& t) { for (auto& f : fs) if (!f(t)) return false; return true; };
}

class TaskManager {
    map<int, Task> tasks;
    vector<shared_ptr<TaskObserver>> observers;
    vector<string> log;
    int nextId = 1;
    mutable mutex m;
    const set<pair<Status, Status>> allowed = {
        {Status::TODO, Status::IN_PROGRESS}, {Status::IN_PROGRESS, Status::DONE},
        {Status::IN_PROGRESS, Status::TODO}, {Status::DONE, Status::TODO}};

    void fire(const Task& t, const string& event) {
        log.push_back("#" + to_string(t.id) + " " + event);
        for (auto& o : observers) o->onEvent(t, event);
    }
public:
    void addObserver(shared_ptr<TaskObserver> o) { lock_guard<mutex> g(m); observers.push_back(o); }

    int create(const string& title, Priority p, int dueDay) {
        lock_guard<mutex> g(m);
        int id = nextId++;
        tasks[id] = Task{id, title, p, dueDay};
        fire(tasks[id], "created");
        return id;
    }
    void assign(int id, const User& u) {
        lock_guard<mutex> g(m);
        Task& t = tasks.at(id);
        t.assignee = &u;
        fire(t, "assigned to " + u.name);
    }
    bool updateStatus(int id, Status s) {
        lock_guard<mutex> g(m);
        Task& t = tasks.at(id);
        if (!allowed.count({t.status, s})) {
            cout << "  rejected: #" << id << " " << name(t.status) << " -> " << name(s) << "\n";
            return false;
        }
        t.status = s;
        fire(t, string("moved to ") + name(s));
        return true;
    }
    vector<Task> search(const Filter& f) const {
        lock_guard<mutex> g(m);
        vector<Task> out;
        for (auto& [id, t] : tasks) if (f(t)) out.push_back(t);
        return out;
    }
    vector<string> history() const { lock_guard<mutex> g(m); return log; }
};

int main() {
    User alice{1, "Alice"}, bob{2, "Bob"};
    TaskManager tm;
    tm.addObserver(make_shared<ConsoleNotifier>());

    int t1 = tm.create("Design login page", Priority::HIGH, 3);
    int t2 = tm.create("Write API docs", Priority::LOW, 7);
    int t3 = tm.create("Fix payment bug", Priority::HIGH, 1);

    tm.assign(t1, alice);
    tm.assign(t2, bob);
    tm.assign(t3, alice);

    tm.updateStatus(t1, Status::IN_PROGRESS);
    tm.updateStatus(t1, Status::DONE);
    tm.updateStatus(t3, Status::DONE);            // rejected: TODO -> DONE

    cout << "Alice's high-priority open tasks:\n";
    for (auto& t : tm.search(allOf({byAssignee(alice.id), byPriority(Priority::HIGH), byStatus(Status::TODO)})))
        cout << "  #" << t.id << " " << t.title << " (due day " << t.dueDay << ")\n";

    cout << "History:\n";
    for (auto& h : tm.history()) cout << "  " << h << "\n";
}
```

## Interview Questions

> [!question]- How would you add reminders for tasks due soon?
> Run a scheduler (a background thread or cron job) that periodically searches with a 'due within N hours and not Done' filter and sends notifications through the same observer interface.

> [!question]- How would you implement undo for status changes?
> Wrap each change in a Command object that stores the previous state, push it onto a history stack, and implement `undo()` by restoring the previous state and firing an event.

> [!question]- How would you scale search to millions of tasks?
> Store tasks in a database with indexes on assignee, status, priority and due date (or a search engine like Elasticsearch for text), and translate filters into queries instead of scanning in memory.

---
[[lld-054-task-management-system-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-056-pubsub-system-design|Next →]]
