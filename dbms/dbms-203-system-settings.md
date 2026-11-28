---
course: DBMS
kind: practice
module: 16
module_name: "Data Modification and Schema Evolution"
order: 203
title: "System Settings"
difficulty: Basic
tags: [dbms, dbms-module-16, sql-practice]
status: todo
---
# System Settings

<span class="badge basic">Basic</span> <span class="badge topic">SQL Practice</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Problem
> An application stores its configuration in `system_settings`. A deployment produced a list of changes in `pending_changes`.
>
> Apply every pending change: if the setting already exists, **update** its value; if it doesn't, **insert** it. Settings that aren't in `pending_changes` stay as they are. Show the final contents of `system_settings`.

## Tables

**system_settings**

| Column | Type | Notes |
|---|---|---|
| setting_name | VARCHAR(50) | Primary key |
| setting_value | VARCHAR(100) | |

**pending_changes**

| Column | Type | Notes |
|---|---|---|
| setting_name | VARCHAR(50) | Primary key |
| new_value | VARCHAR(100) | |

## Example

**system_settings** (before)

| setting_name | setting_value |
|---|---|
| max_connections | 100 |
| timeout_ms | 3000 |
| log_level | INFO |

**pending_changes**

| setting_name | new_value |
|---|---|
| timeout_ms | 5000 |
| log_level | DEBUG |
| cache_size_mb | 256 |

**system_settings** (after)

| setting_name | setting_value |
|---|---|
| cache_size_mb | 256 |
| log_level | DEBUG |
| max_connections | 100 |
| timeout_ms | 5000 |

## Hints

> [!tip]- Hint 1
> You need "insert or update" for each pending row. Doing a SELECT first and then choosing INSERT or UPDATE is two statements and racy.

> [!tip]- Hint 2
> `INSERT ... SELECT ... ON DUPLICATE KEY UPDATE` handles all pending rows in one atomic statement, using the primary key on `setting_name` to detect existing settings.

## Approach

> [!note]- Approach
> Insert every row from `pending_changes` into `system_settings`. When `setting_name` already exists, the primary-key collision triggers `ON DUPLICATE KEY UPDATE`, which overwrites the value instead of failing. New names are simply inserted. One statement, atomic, no race between checking and writing.

## Solution

> [!success]- SQL (MySQL)
> ```sql
> INSERT INTO system_settings (setting_name, setting_value)
> SELECT p.setting_name, p.new_value
> FROM pending_changes p
> ON DUPLICATE KEY UPDATE setting_value = p.new_value;
>
> SELECT setting_name, setting_value
> FROM system_settings
> ORDER BY setting_name;
> ```

---
[[dbms-202-delete-vs-truncate-vs-drop|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-204-employee-salary|Next →]]
