---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 70
title: "Streaming Protocols"
difficulty: Core
tags: [lld, lld-module-13]
status: todo
---
# Streaming Protocols

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> **Streaming protocols** decide how audio and video travel from server to player. Modern on-demand streaming uses **HTTP-based adaptive bitrate (ABR)** protocols, **HLS** and **MPEG-DASH**: media is cut into small segments at several quality levels, listed in a **manifest**, and the player picks the quality of each next segment based on measured bandwidth. Live, low-latency and two-way media use **RTMP** (ingest) and **WebRTC** (real-time).

## Key Points

- **Progressive download:** the player fetches one file over HTTP and plays while downloading. Simple, but one fixed quality and wasted bandwidth if the user stops.
- **HLS (HTTP Live Streaming, Apple):** `.m3u8` playlists pointing to segments (TS or fMP4), typically 2–6 s each; works through CDNs and firewalls.
- **MPEG-DASH:** open standard with an XML manifest (`.mpd`); codec-agnostic; same segment-and-manifest idea.
- **Adaptive bitrate:** the player switches between renditions (e.g. 96, 160, 320 kbps audio) per segment based on throughput and buffer level.
- **RTMP:** TCP-based, low latency; today mainly for **ingest** from the broadcaster to the server, which repackages into HLS / DASH.
- **WebRTC:** UDP-based (SRTP), sub-second latency, peer-to-peer capable; for calls and interactive live streams.
- Segment-based HTTP streaming scales because segments are just cacheable files on a **CDN**.

## Example

```mermaid
flowchart LR
    A[Source audio or video] --> B[Encoder: multiple bitrates]
    B --> C[Segmenter: 2-6 s chunks]
    C --> D[Manifest: m3u8 or mpd]
    C --> E[(Origin storage)]
    D --> E
    E --> F[CDN edge]
    F --> G[Player]
    G -->|measures bandwidth| H{Next segment quality}
    H -->|fast network| I[Request high bitrate]
    H -->|slow network| J[Request low bitrate]
    I --> F
    J --> F
```

| Protocol | Transport | Typical latency | Main use |
|---|---|---|---|
| Progressive download | HTTP / TCP | n/a (file) | Simple clips |
| HLS | HTTP / TCP | 6–30 s (LL-HLS ~2 s) | On-demand + live to many viewers |
| MPEG-DASH | HTTP / TCP | 6–30 s (low-latency ~2 s) | On-demand + live, non-Apple |
| RTMP | TCP | 2–5 s | Ingest from broadcaster |
| WebRTC | UDP (SRTP) | < 1 s | Calls, interactive live |

## Interview Questions

> [!question]- How does adaptive bitrate streaming work?
> The content is encoded at several bitrates and split into short segments listed in a manifest. The player downloads segments one by one, measures throughput and buffer health, and chooses the bitrate of each next segment so playback continues without stalling.

> [!question]- HLS vs DASH?
> Both are HTTP segment-based ABR protocols. HLS (Apple) uses m3u8 playlists and is required on Apple devices; DASH is an open ISO standard with an XML MPD manifest and is codec-agnostic. Many services package both from the same fMP4 segments (CMAF).

> [!question]- Why not use WebRTC for every stream?
> WebRTC gives sub-second latency but needs stateful real-time servers (SFUs) and doesn't benefit from ordinary CDN caching, so it's expensive to scale to millions of viewers. HLS / DASH segments are plain cacheable files, so they scale cheaply when a few seconds of delay is acceptable.

---
[[lld-069-music-streaming-platform-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-071-music-streaming-platform-code|Next →]]
