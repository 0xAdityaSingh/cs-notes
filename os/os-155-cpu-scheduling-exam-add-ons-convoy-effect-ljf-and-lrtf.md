---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 155
title: "CPU Scheduling Exam Add-ons: Convoy Effect, LJF, and LRTF"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# CPU Scheduling Exam Add-ons: Convoy Effect, LJF, and LRTF

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> A few scheduling topics show up mainly in exams. The **convoy effect** is FCFS's weakness: short jobs pile up behind one long job. **Longest Job First (LJF)** is SJF in reverse: it runs the **longest** burst first (non-preemptive). **Longest Remaining Time First (LRTF)** is its preemptive version: at every time unit, the job with the **most remaining time** runs.

## Key Points

- **Convoy effect:** one CPU-bound job holds the CPU while many I/O-bound jobs wait, then they all rush the I/O devices together, so both the CPU and devices sit idle in turns.
- **LJF:** non-preemptive; maximises the waiting time of short jobs, so it's rarely useful.
- **LRTF:** preemptive; re-checks every time unit, so it causes many context switches and all jobs tend to finish late, close together.
- Ties in LJF / LRTF are usually broken by **earlier arrival** (then lower process ID). State your assumption.
- Both can **starve** short jobs, and both give poor average waiting time.

## Example

Same processes for both: P1 (AT 0, BT 3), P2 (AT 1, BT 6), P3 (AT 2, BT 4), P4 (AT 3, BT 2).

**LJF (non-preemptive)**

| Process | AT | BT | CT | TAT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 3 | 3 | 3 | 0 |
| P2 | 1 | 6 | 9 | 8 | 2 |
| P3 | 2 | 4 | 13 | 11 | 7 |
| P4 | 3 | 2 | 15 | 12 | 10 |

![[gantt-28623a4f.svg]]

Only P1 has arrived at 0, so it runs first; then the longest waiting job each time. Average TAT = 34/4 = **8.5**, average WT = 19/4 = **4.75**.

**LRTF (preemptive, ties broken by earlier arrival)**

| Process | AT | BT | CT | TAT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 3 | 12 | 12 | 9 |
| P2 | 1 | 6 | 13 | 12 | 6 |
| P3 | 2 | 4 | 14 | 12 | 8 |
| P4 | 3 | 2 | 15 | 12 | 10 |

![[gantt-ffb97c9d.svg]]

Remaining times get levelled out, so every job finishes near the end. Average TAT = 48/4 = **12**, average WT = 33/4 = **8.25**.

## Interview Questions

> [!question]- What is the convoy effect?
> In FCFS, a long CPU-bound process holds the CPU while short or I/O-bound processes queue behind it, which raises average waiting time and leaves I/O devices idle.

> [!question]- Difference between LJF and LRTF?
> LJF is non-preemptive and picks the process with the longest burst when the CPU becomes free. LRTF is preemptive and, at every time unit, runs the process with the longest remaining time.

> [!question]- Why are LJF and LRTF rarely used?
> They maximise waiting time for short jobs, give poor average turnaround and waiting times, and (LRTF) cause very many context switches.

---
[[os-154-os-concepts-in-backend-systems-and-databases|← Prev]] · [[00-os-index|Operating Systems]] · [[os-156-must-know-os-interview-and-exam-checklist|Next →]]
