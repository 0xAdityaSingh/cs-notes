---
course: DBMS
kind: lesson
module: 16
module_name: "Data Modification and Schema Evolution"
order: 202
title: "DELETE vs. TRUNCATE vs. DROP"
difficulty: Core
tags: [dbms, dbms-module-16]
status: todo
---
# DELETE vs. TRUNCATE vs. DROP

<span class="badge core">Core</span> <span class="badge topic">DBMS</span> <span class="badge topic">Module 16: Data Modification and Schema Evolution</span>

> [!abstract] Concept
> `DELETE`, `TRUNCATE` and `DROP` all remove data, at three different levels. **DELETE** removes chosen rows (DML, transactional). **TRUNCATE** removes all rows but keeps the table (DDL). **DROP** removes the table itself: rows, structure, indexes, triggers and privileges.

## Key Points

- DELETE: `WHERE` allowed, triggers fire, rollback possible, AUTO_INCREMENT not reset, slow for many rows.
- TRUNCATE: all rows, structure stays, fast, AUTO_INCREMENT reset, implicit commit, no triggers.
- DROP: table gone; dependent views become invalid; foreign keys referencing it block the drop.
- Only DELETE respects `ON DELETE CASCADE` row by row; TRUNCATE is refused on referenced tables.
- Recovery after TRUNCATE/DROP needs a backup or point-in-time recovery from binlogs.

## Example

| | DELETE | TRUNCATE | DROP |
|---|---|---|---|
| Type | DML | DDL | DDL |
| Removes | Selected rows | All rows | Rows + table definition |
| `WHERE` | Yes | No | No |
| Rollback | Yes | No (implicit commit) | No (implicit commit) |
| Triggers | Fire | Don't fire | Removed with the table |
| AUTO_INCREMENT | Kept | Reset | Gone |
| Speed on big tables | Slow (row by row) | Fast | Fast |
| Space | Reusable inside the table | Released | Released |
| Privilege | DELETE | DROP | DROP |

## Interview Questions

> [!question]- Compare DELETE, TRUNCATE and DROP.
> DELETE is DML that removes selected rows, logs each one, fires triggers and can be rolled back. TRUNCATE is DDL that quickly empties the whole table, resets AUTO_INCREMENT and can't be rolled back. DROP removes the table entirely, including its structure and indexes.

> [!question]- Which one would you use to clear a 100-million-row staging table?
> TRUNCATE: it's nearly instant and frees space, whereas DELETE would generate huge undo/redo and take a long time. Use DELETE only if you need a WHERE, triggers or the ability to roll back.

> [!question]- After TRUNCATE, does the next AUTO_INCREMENT id restart?
> Yes, it resets to the starting value. After DELETE (even of all rows), the counter continues from where it was.

---
[[dbms-201-truncate|← Prev]] · [[00-dbms-index|DBMS]] · [[dbms-203-system-settings|Next →]]
