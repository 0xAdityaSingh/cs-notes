---
course: Computer Networks
module: 8
module_name: "Application Layer"
order: 70
title: "File Transfer Protocol"
difficulty: Basic
tags: [cn, cn-module-8]
status: todo
---
# File Transfer Protocol

<span class="badge basic">Basic</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 8: Application Layer</span>

> [!abstract] Concept
> **FTP (File Transfer Protocol)** transfers files between a client and a server over TCP. It uses **two connections**: a **control connection** (port 21) for commands and replies, and a separate **data connection** for each file transfer or directory listing. FTP sends everything, including passwords, in **plain text**.

## Key Points

- Control connection: commands like `USER`, `PASS`, `LIST`, `RETR` (download), `STOR` (upload), `QUIT`.
- **Active mode:** the server connects back to the client (from port 20); often blocked by client firewalls/NAT.
- **Passive mode (PASV):** the client opens the data connection to a port the server specifies; works through NAT.
- Stateful: the server remembers the current directory and login during the session.
- Insecure. Use **SFTP** (file transfer over SSH, port 22) or **FTPS** (FTP over TLS) instead.
- Other options: SCP, rsync, HTTPS uploads, cloud object storage.

## Example

```mermaid
sequenceDiagram
    participant C as Client
    participant S as FTP server
    C->>S: control connection to port 21
    C->>S: USER alice / PASS secret (plain text)
    S-->>C: 230 Login successful
    C->>S: PASV
    S-->>C: 227 Entering Passive Mode (port 50123)
    C->>S: open data connection to port 50123
    C->>S: RETR report.pdf (on control connection)
    S-->>C: file bytes (on data connection)
    S-->>C: 226 Transfer complete
```

## Interview Questions

> [!question]- Why does FTP use two connections?
> One persistent control connection carries commands and replies, while separate data connections carry file contents and listings, so commands can be sent independently of data transfers. This is called out-of-band control.

> [!question]- Active vs passive FTP?
> In active mode the server opens the data connection back to the client, which firewalls and NAT often block. In passive mode the client opens both connections, so it works behind NAT.

> [!question]- Why is FTP considered insecure, and what replaces it?
> It sends credentials and data unencrypted. SFTP (over SSH) or FTPS (over TLS) provide encryption.

---
[[cn-069-websockets|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-071-email-protocols|Next →]]
