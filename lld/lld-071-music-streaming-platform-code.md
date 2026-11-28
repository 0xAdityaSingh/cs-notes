---
course: Low-Level Design
module: 13
module_name: "Interview Problems (Part-3)"
order: 71
title: "Music Streaming Platform Code"
difficulty: Pro
tags: [lld, lld-module-13]
status: todo
---
# Music Streaming Platform Code

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 13: Interview Problems (Part-3)</span>

> [!abstract] Concept
> A complete, runnable C++17 implementation of the [[lld-069-music-streaming-platform-design|Music Streaming Platform]] core: a catalogue with search, playlists, and a `Player` whose behaviour depends on its **State** (stopped / playing / paused), with a swappable **play-order Strategy** (sequential, shuffle, repeat one) and an **adaptive bitrate** picker for streaming.

## Key Points

- `PlayerState` interface with `StoppedState`, `PlayingState`, `PausedState`: each decides what `play()` and `pause()` do (State pattern).
- `PlayOrder` interface with `SequentialOrder`, `ShuffleOrder` (Fisher-Yates permutation, seeded for a reproducible demo), `RepeatOneOrder` (Strategy).
- `Catalog::search` does a case-insensitive substring match on title and artist.
- `StreamingService::pickBitrate` chooses the highest rendition below 80% of measured bandwidth.
- Free users get an ad every 3 songs; premium users don't.
- The demo prints the play sequence for each order and the chosen bitrates.

## Example

```cpp
#include <algorithm>
#include <cctype>
#include <iostream>
#include <memory>
#include <numeric>
#include <random>
#include <string>
#include <vector>

struct Song {
    std::string id, title, artist;
    int durationSec;
};

std::string lower(std::string s) {
    for (auto& c : s) c = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
    return s;
}

class Catalog {
public:
    void add(Song s) { songs_.push_back(std::move(s)); }
    std::vector<Song> search(const std::string& q) const {
        std::vector<Song> out;
        for (auto& s : songs_)
            if (lower(s.title).find(lower(q)) != std::string::npos ||
                lower(s.artist).find(lower(q)) != std::string::npos)
                out.push_back(s);
        return out;
    }
private:
    std::vector<Song> songs_;
};

struct Playlist {
    std::string name;
    std::vector<Song> songs;
};

// Strategy: which song comes next
struct PlayOrder {
    virtual ~PlayOrder() = default;
    virtual void reset(size_t n) { (void)n; }
    virtual size_t next(size_t cur, size_t n) = 0;
};
struct SequentialOrder : PlayOrder {
    size_t next(size_t cur, size_t n) override { return (cur + 1) % n; }
};
struct RepeatOneOrder : PlayOrder {
    size_t next(size_t cur, size_t) override { return cur; }
};
struct ShuffleOrder : PlayOrder {
    std::vector<size_t> perm;
    size_t pos = 0;
    std::mt19937 rng{42};  // fixed seed: reproducible demo
    void reset(size_t n) override {
        perm.resize(n);
        std::iota(perm.begin(), perm.end(), 0);
        std::shuffle(perm.begin(), perm.end(), rng);  // Fisher-Yates
        pos = 0;
    }
    size_t next(size_t, size_t n) override {
        if (++pos >= n) reset(n);                    // every song once, then reshuffle
        return perm[pos];
    }
};

class Player;

// State: what play/pause mean right now
struct PlayerState {
    virtual ~PlayerState() = default;
    virtual void play(Player& p) = 0;
    virtual void pause(Player& p) = 0;
    virtual std::string name() const = 0;
};

class Player {
public:
    Player(bool premium);
    void load(const Playlist& pl) {
        list_ = pl;
        order_->reset(list_.songs.size());
        cur_ = dynamic_cast<ShuffleOrder*>(order_.get()) ? static_cast<ShuffleOrder*>(order_.get())->perm[0] : 0;
    }
    void setOrder(std::unique_ptr<PlayOrder> o) {
        order_ = std::move(o);
        if (!list_.songs.empty()) load(list_);
    }
    void play() { state_->play(*this); }
    void pause() { state_->pause(*this); }
    void next() {
        cur_ = order_->next(cur_, list_.songs.size());
        if (++played_ % 3 == 0 && !premium_) std::cout << " [ad]";
    }
    const Song& current() const { return list_.songs[cur_]; }
    std::string stateName() const { return state_->name(); }
    void setState(std::unique_ptr<PlayerState> s) { state_ = std::move(s); }

private:
    Playlist list_;
    size_t cur_ = 0;
    int played_ = 0;
    bool premium_;
    std::unique_ptr<PlayOrder> order_ = std::make_unique<SequentialOrder>();
    std::unique_ptr<PlayerState> state_;
};

struct PausedState;
struct PlayingState : PlayerState {
    void play(Player&) override {}                     // already playing
    void pause(Player& p) override;
    std::string name() const override { return "PLAYING"; }
};
struct PausedState : PlayerState {
    void play(Player& p) override { p.setState(std::make_unique<PlayingState>()); }
    void pause(Player&) override {}
    std::string name() const override { return "PAUSED"; }
};
struct StoppedState : PlayerState {
    void play(Player& p) override { p.setState(std::make_unique<PlayingState>()); }
    void pause(Player&) override {}                    // nothing to pause
    std::string name() const override { return "STOPPED"; }
};
void PlayingState::pause(Player& p) { p.setState(std::make_unique<PausedState>()); }

Player::Player(bool premium) : premium_(premium), state_(std::make_unique<StoppedState>()) {}

struct StreamingService {
    std::vector<int> renditionsKbps{96, 160, 320};
    int pickBitrate(int bandwidthKbps) const {
        int best = renditionsKbps.front();
        for (int r : renditionsKbps)
            if (r <= bandwidthKbps * 0.8) best = r;    // keep 20% headroom
        return best;
    }
};

int main() {
    Catalog cat;
    cat.add({"s1", "Blinding Lights", "The Weeknd", 200});
    cat.add({"s2", "Levitating", "Dua Lipa", 203});
    cat.add({"s3", "Save Your Tears", "The Weeknd", 215});
    cat.add({"s4", "Peaches", "Justin Bieber", 198});
    cat.add({"s5", "Stay", "The Kid LAROI", 141});

    auto hits = cat.search("weeknd");
    std::cout << "search 'weeknd': " << hits.size() << " songs" << std::endl;

    Playlist pl{"Mix", {}};
    for (auto& s : cat.search("")) pl.songs.push_back(s);   // whole catalogue

    Player p(false);   // free user
    p.load(pl);
    std::cout << "state " << p.stateName();
    p.pause();  std::cout << " -> pause: " << p.stateName();
    p.play();   std::cout << " -> play: " << p.stateName();
    p.pause();  std::cout << " -> pause: " << p.stateName();
    p.play();   std::cout << " -> play: " << p.stateName() << std::endl;

    auto run = [&](const std::string& label) {
        std::cout << label << ": " << p.current().title;
        for (int i = 0; i < 5; i++) { p.next(); std::cout << " | " << p.current().title; }
        std::cout << std::endl;
    };
    run("sequential");
    p.setOrder(std::make_unique<ShuffleOrder>());
    run("shuffle");
    p.setOrder(std::make_unique<RepeatOneOrder>());
    run("repeat one");

    StreamingService ss;
    for (int bw : {100, 250, 500})
        std::cout << "bandwidth " << bw << " kbps -> stream at " << ss.pickBitrate(bw) << " kbps" << std::endl;
    return (hits.size() == 2 && ss.pickBitrate(250) == 160 && ss.pickBitrate(500) == 320) ? 0 : 1;
}
```

## Interview Questions

> [!question]- How does the State pattern simplify the player?
> Instead of if/else chains on a status enum in every method, each state class implements play() and pause() for itself (e.g. pausing while STOPPED does nothing, pausing while PLAYING moves to PAUSED). Adding a state such as BUFFERING means adding a class, not editing every method.

> [!question]- Why is the shuffle a precomputed permutation instead of random picks?
> Random picks repeat songs and can starve others. A Fisher-Yates permutation plays every song exactly once per cycle in a random order, and reshuffles when the cycle ends, which is what users expect from shuffle.

> [!question]- How is the streaming bitrate chosen?
> The service keeps several renditions (96, 160, 320 kbps) and picks the highest one that fits within about 80% of the measured bandwidth, leaving headroom so small throughput dips don't stall playback. Real players also look at buffer level and switch per segment.

---
[[lld-070-streaming-protocols|← Prev]] · [[00-lld-index|Low-Level Design]]
