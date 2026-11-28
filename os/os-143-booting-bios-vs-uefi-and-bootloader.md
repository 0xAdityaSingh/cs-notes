---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 143
title: "Booting, BIOS vs UEFI, and Bootloader"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Booting, BIOS vs UEFI, and Bootloader

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **Booting** is the sequence that takes a computer from power-on to a running OS. Firmware (**BIOS** on older PCs, **UEFI** on modern ones) initialises hardware and runs a **bootloader** (e.g. GRUB, Windows Boot Manager), which loads the **kernel** into memory. The kernel then initialises itself and starts the first user process (**init / systemd**).

## Key Points

- Power on → CPU starts executing firmware from ROM/flash at a fixed address.
- **POST** (Power-On Self-Test) checks and initialises hardware.
- **BIOS:** 16-bit, reads the **MBR** (first 512-byte sector) for a tiny stage-1 bootloader; MBR disks max 2 TB and 4 primary partitions.
- **UEFI:** 32/64-bit, reads boot applications (`.efi`) from the **EFI System Partition**; uses **GPT** (huge disks, 128 partitions), **Secure Boot**, faster boot.
- Bootloader loads the kernel and **initramfs**, passes boot parameters, and jumps to the kernel.
- Kernel sets up memory management, drivers and mounts the root file system, then starts **PID 1** (systemd), which starts services.

## Example

```mermaid
flowchart TD
    A[Power on] --> B["Firmware: BIOS or UEFI"]
    B --> C[POST: hardware checks]
    C --> D{Firmware type}
    D -->|BIOS| E["MBR (first sector) → stage-1 bootloader"]
    D -->|UEFI| F["EFI System Partition → bootloader .efi"]
    E --> G["Bootloader (GRUB)"]
    F --> G
    G --> H[Load kernel + initramfs]
    H --> I[Kernel initialises memory, drivers, mounts root FS]
    I --> J["PID 1: init / systemd"]
    J --> K[Services, login]
```

| | BIOS (legacy) | UEFI |
|---|---|---|
| Mode | 16-bit real mode | 32/64-bit |
| Partition scheme | MBR (≤ 2 TB, 4 primary) | GPT (huge disks, 128 partitions) |
| Boot code location | First disk sector | EFI System Partition (FAT files) |
| Secure Boot | No | Yes |

## Interview Questions

> [!question]- Describe the boot process of a computer.
> On power-on the CPU runs firmware (BIOS/UEFI), which performs POST and locates a bootloader (via the MBR or the EFI System Partition). The bootloader loads the kernel and initramfs into memory and jumps to it; the kernel initialises hardware and memory, mounts the root file system, and starts the first user process (init/systemd), which brings up services.

> [!question]- BIOS vs UEFI?
> BIOS is legacy 16-bit firmware that boots from code in the disk's MBR and is limited to MBR partitioning. UEFI is modern firmware that boots .efi programs from a dedicated partition, supports GPT for large disks, Secure Boot, and faster, more flexible booting.

> [!question]- What is a bootloader?
> A small program started by the firmware whose job is to load the OS kernel (and initial RAM disk) into memory, pass it parameters, and transfer control to it. It may also offer a menu to choose between OSes, as GRUB does.

---
[[os-142-event-based-i-o-and-network-i-o-path|← Prev]] · [[00-os-index|Operating Systems]] · [[os-144-users-groups-authentication-and-authorization|Next →]]
