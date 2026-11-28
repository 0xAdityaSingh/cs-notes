---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 54
title: "Task Management System Design"
difficulty: Core
tags: [lld, lld-module-11]
status: todo
---
# Task Management System Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> Design a **task management system** (like a simple Jira or Trello). Users create tasks with a title, description, due date, priority and assignee. Tasks move through statuses (To Do, In Progress, Done), can be filtered and searched, and assignees are **notified** when a task is assigned or its status changes.

## Key Points

- **Functional:** create, update and delete tasks; assign to users; change status; set priority and due date; search and filter (by assignee, status, priority); notify watchers on changes; keep an activity history.
- **Non-functional:** consistent updates under concurrent edits, fast search, easy to add new filters or notification channels.
- **Core entities:** `User`, `Task`, `TaskStatus` (enum), `Priority` (enum), `TaskManager` (service), `TaskFilter` (strategy), `TaskObserver` (notifications), `ActivityLog`.
- `TaskManager` is the single entry point that validates operations and fires events.
- Status transitions can be validated (e.g. Done can only be reopened to To Do).
- Filters are composable strategies so new search criteria don't change `TaskManager`.

## Example

**Class diagram**

```mermaid
classDiagram
    class TaskManager {
        -Map tasks
        -List observers
        +createTask(string title, Priority p, int dueDay) Task
        +assign(int taskId, User u)
        +updateStatus(int taskId, TaskStatus s)
        +search(TaskFilter f) List
        +addObserver(TaskObserver o)
    }
    class Task {
        +int id
        +string title
        +TaskStatus status
        +Priority priority
        +int dueDay
        +User assignee
    }
    class User {
        +int id
        +string name
    }
    class TaskStatus {
        <<enumeration>>
        TODO
        IN_PROGRESS
        DONE
    }
    class Priority {
        <<enumeration>>
        LOW
        MEDIUM
        HIGH
    }
    class TaskFilter {
        <<interface>>
        +matches(Task t) bool
    }
    class TaskObserver {
        <<interface>>
        +onEvent(Task t, string event)
    }
    class EmailNotifier
    class ByAssignee
    class ByStatus
    TaskManager --> Task
    Task --> User
    Task --> TaskStatus
    Task --> Priority
    TaskManager ..> TaskFilter
    TaskManager --> TaskObserver
    TaskFilter <|.. ByAssignee
    TaskFilter <|.. ByStatus
    TaskObserver <|.. EmailNotifier
```

**Assigning a task**

```mermaid
sequenceDiagram
    participant C as Client
    participant TM as TaskManager
    participant T as Task
    participant O as Observers
    C->>TM: assign(taskId, user)
    TM->>T: set assignee
    TM->>O: onEvent(task, "assigned")
    O-->>C: notification sent to assignee
```

**Patterns used**
- [[lld-024-observer-pattern|Observer]]: notifiers (email, Slack, in-app) subscribe to task events.
- [[lld-025-strategy-pattern|Strategy]]: each search filter is a strategy; filters can be combined.
- [[lld-026-command-pattern|Command]] (optional): wrap updates as commands for undo and the activity log.

## Interview Questions

> [!question]- How do you design search so new filters are easy to add?
> Define a `TaskFilter` interface with `matches(task)`. Each criterion (assignee, status, priority, due before) is a class. An `AndFilter` combines filters. `TaskManager::search` just applies the filter, so adding a criterion is a new class with no changes elsewhere.

> [!question]- How would you handle two users updating the same task at the same time?
> Use optimistic locking: each task has a version number; an update succeeds only if the version hasn't changed since it was read, otherwise the client retries or is shown a conflict.

> [!question]- How would you support subtasks?
> Give `Task` a list of child task IDs (or apply the Composite pattern), and define rules like 'a parent can't be Done until all subtasks are Done'.

---
[[lld-053-vending-machine-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-055-task-management-system-code|Next →]]
