---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 69
title: "Music Streaming Platform Design"
difficulty: Core
tags: [lld, lld-module-13]
status: todo
---
# Music Streaming Platform Design

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> Design a **music streaming platform** (like Spotify): users search the catalogue, **play songs**, create **playlists**, follow artists, and get recommendations. Playback supports play / pause / next / previous / shuffle / repeat. Free users hear ads; premium users can download songs. Audio is served in chunks at a bitrate suited to the network.

## Key Points

- **Functional:** search songs / albums / artists, play controls, playlists (create, add, remove, share), queue, shuffle and repeat modes, likes, free vs premium.
- **Core entities:** `User` (subscription), `Song` (title, duration, audio URL per bitrate), `Album`, `Artist`, `Playlist`, `Player` (current song, state, queue), `SearchService`, `StreamingService`.
- **Player state:** STOPPED / PLAYING / PAUSED via the [[lld-028-state-pattern|State]] pattern.
- **Play order** (sequential, shuffle, repeat one) as a [[lld-025-strategy-pattern|Strategy]]; walk playlists with an [[lld-023-iterator-pattern|Iterator]].
- **Play controls** as [[lld-026-command-pattern|Commands]] (also enables undo / history); new-release alerts via [[lld-024-observer-pattern|Observer]].
- **Streaming:** audio chunks over HTTP with adaptive bitrate; see [[lld-070-streaming-protocols|Streaming Protocols]].
- **Non-functional:** low start-up latency (CDN), high read throughput, catalogue rarely changes (cache heavily).

## Example

```mermaid
classDiagram
    class User {
        +string id
        +Subscription plan
        +List~Playlist~ playlists
    }
    class Song {
        +string id
        +string title
        +int durationSec
        +Artist artist
        +urlFor(bitrate) string
    }
    class Artist {
        +string id
        +string name
    }
    class Playlist {
        +string id
        +string name
        +List~Song~ songs
        +add(song)
        +remove(songId)
    }
    class Player {
        +PlayerState state
        +Song current
        +play()
        +pause()
        +next()
        +previous()
        +setOrder(strategy)
    }
    class PlayOrderStrategy {
        <<interface>>
        +nextIndex(current, size) int
    }
    class SequentialOrder
    class ShuffleOrder
    class RepeatOneOrder
    class StreamingService {
        +stream(song, bandwidth) chunks
    }
    User "1" --> "*" Playlist
    Playlist "1" --> "*" Song
    Song --> Artist
    Player --> Song
    Player --> PlayOrderStrategy
    PlayOrderStrategy <|.. SequentialOrder
    PlayOrderStrategy <|.. ShuffleOrder
    PlayOrderStrategy <|.. RepeatOneOrder
    Player --> StreamingService
```

```mermaid
sequenceDiagram
    participant U as User
    participant P as Player
    participant S as StreamingService
    participant C as CDN
    U->>P: play(song)
    P->>P: state STOPPED to PLAYING
    P->>S: stream(song, bandwidth)
    S->>S: pick bitrate for bandwidth
    S->>C: GET chunk 1 at chosen bitrate
    C-->>P: audio chunk
    P-->>U: audio starts
    loop every chunk
        P->>S: next chunk, report bandwidth
        S->>C: GET chunk n
        C-->>P: audio chunk
    end
    U->>P: next()
    P->>P: index from PlayOrderStrategy
```

Full implementation: [[lld-071-music-streaming-platform-code|Music Streaming Platform Code]].

## Interview Questions

> [!question]- Which patterns would you use for the player?
> State for PLAYING / PAUSED / STOPPED (each state decides what play and pause mean), Strategy for play order (sequential, shuffle, repeat one), Command for user actions (play, pause, next) to support queues and undo, Iterator to traverse playlists, and Observer for notifications such as new releases.

> [!question]- How do you implement shuffle so every song plays once before repeating?
> Generate a random permutation of the playlist indices (Fisher-Yates) when shuffle is turned on, then walk that permutation in order. When it's exhausted, reshuffle. Picking a random song each time would repeat songs and skip others.

> [!question]- How does the platform keep playback smooth on a weak network?
> Songs are encoded at several bitrates and split into small chunks served from a CDN. The client measures throughput and buffer level and requests the next chunk at the highest bitrate it can sustain (adaptive bitrate), keeping a buffer ahead of the playhead.

---
[[lld-068-ride-booking-app-code|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-070-streaming-protocols|Next →]]
