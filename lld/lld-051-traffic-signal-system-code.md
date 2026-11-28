---
course: Low-Level Design
module: 11
module_name: "Interview Problems (Part-1)"
order: 51
title: "Traffic Signal System (Code)"
difficulty: Pro
tags: [lld, lld-module-11]
status: todo
---
# Traffic Signal System (Code)

<span class="badge pro">Pro</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 11: Interview Problems (Part-1)</span>

> [!abstract] Concept
> This program implements the traffic signal design with a **simulated clock** (`tick(seconds)`) so it runs instantly and deterministically. Lights use the **State pattern**: each state returns its successor. The controller groups lights into **phases**, asks a **TimingStrategy** for each green duration, supports an **emergency override**, and checks the safety rule (at most one phase not red) on every simulated second.

## Key Points

- `LightState::next()` returns a new state object, and `TrafficLight::next()` swaps it in: no object deletes itself mid-call.
- Phase change is always green → yellow → red → next phase green; the controller never sets colours directly.
- `AdaptiveTiming` gives `base + 2 s per waiting car`, capped at 60 s; `FixedTiming` returns the phase's configured time.
- Emergency: if the requested phase is green, nothing changes; otherwise the current green is cut to yellow immediately and the requested phase goes next.
- `safe()` runs after every simulated second; `main()` returns 1 if a conflict ever appears.
- No threads needed: the controller is driven by ticks. In a real device a timer thread or interrupt would call `tick(1)`.

## Example

```cpp
#include <algorithm>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

enum class Color { Red, Yellow, Green };

const char* colorName(Color c) {
    switch (c) {
        case Color::Red:    return "RED";
        case Color::Yellow: return "YELLOW";
        case Color::Green:  return "GREEN";
    }
    return "?";
}

// State pattern: each state knows its colour and its successor.
class LightState {
public:
    virtual ~LightState() = default;
    virtual Color color() const = 0;
    virtual std::unique_ptr<LightState> next() const = 0;
};

class RedState : public LightState {
public:
    Color color() const override { return Color::Red; }
    std::unique_ptr<LightState> next() const override;
};
class GreenState : public LightState {
public:
    Color color() const override { return Color::Green; }
    std::unique_ptr<LightState> next() const override;
};
class YellowState : public LightState {
public:
    Color color() const override { return Color::Yellow; }
    std::unique_ptr<LightState> next() const override { return std::make_unique<RedState>(); }
};
std::unique_ptr<LightState> RedState::next() const { return std::make_unique<GreenState>(); }
std::unique_ptr<LightState> GreenState::next() const { return std::make_unique<YellowState>(); }

class TrafficLight {
public:
    explicit TrafficLight(std::string road) : road_(std::move(road)), state_(std::make_unique<RedState>()) {}
    void next() { state_ = state_->next(); }
    Color color() const { return state_->color(); }
    const std::string& road() const { return road_; }
private:
    std::string road_;
    std::unique_ptr<LightState> state_;
};

struct Phase {
    std::string name;
    std::vector<TrafficLight*> lights;
    int greenSeconds;
    int yellowSeconds;
    int waitingCars = 0;                           // from road sensors
};

// Strategy: how long a phase stays green.
class TimingStrategy {
public:
    virtual ~TimingStrategy() = default;
    virtual int greenTime(const Phase& p) const = 0;
};
class FixedTiming : public TimingStrategy {
public:
    int greenTime(const Phase& p) const override { return p.greenSeconds; }
};
class AdaptiveTiming : public TimingStrategy {
public:
    int greenTime(const Phase& p) const override { return std::min(60, p.greenSeconds + 2 * p.waitingCars); }
};

class TrafficController {
public:
    TrafficController(std::vector<Phase> phases, std::unique_ptr<TimingStrategy> timing)
        : phases_(std::move(phases)), timing_(std::move(timing)) {}

    void setTiming(std::unique_ptr<TimingStrategy> t) { timing_ = std::move(t); }
    Phase& phase(int i) { return phases_[i]; }

    void start() { turnGreen(0); }

    void tick(int seconds) {
        for (int s = 0; s < seconds; s++) {
            now_++;
            if (--timeLeft_ == 0) advance();
            if (!safe()) violations_++;
        }
    }

    void requestEmergency(int phaseIndex) {
        log("emergency request for " + phases_[phaseIndex].name);
        if (phaseIndex == current_ && color(current_) == Color::Green) return;  // already green
        pending_ = phaseIndex;
        if (color(current_) == Color::Green) setPhase(current_, phases_[current_].yellowSeconds);  // cut green short
    }

    int violations() const { return violations_; }
    const std::vector<std::string>& events() const { return events_; }

private:
    Color color(int i) const { return phases_[i].lights.front()->color(); }

    void setPhase(int i, int duration) {           // move every light in phase i one state forward
        for (auto* l : phases_[i].lights) l->next();
        timeLeft_ = duration;
        log(phases_[i].name + " " + colorName(color(i)) + " for " + std::to_string(duration) + "s");
    }

    void turnGreen(int i) {
        current_ = i;
        setPhase(i, timing_->greenTime(phases_[i]));
    }

    void advance() {
        if (color(current_) == Color::Green) {
            setPhase(current_, phases_[current_].yellowSeconds);
        } else {                                   // yellow -> red, then the next phase goes green
            for (auto* l : phases_[current_].lights) l->next();
            log(phases_[current_].name + " RED");
            int next = pending_ >= 0 ? pending_ : (current_ + 1) % (int)phases_.size();
            pending_ = -1;
            turnGreen(next);
        }
    }

    bool safe() const {                            // at most one phase may be non-red
        int active = 0;
        for (auto& p : phases_) active += p.lights.front()->color() != Color::Red;
        return active <= 1;
    }

    void log(const std::string& e) { events_.push_back("t=" + std::to_string(now_) + "  " + e); }

    std::vector<Phase> phases_;
    std::unique_ptr<TimingStrategy> timing_;
    int current_ = 0, timeLeft_ = 0, now_ = 0, pending_ = -1, violations_ = 0;
    std::vector<std::string> events_;
};

int main() {
    TrafficLight north("north"), south("south"), east("east"), west("west");
    TrafficController c({{"North-South", {&north, &south}, 30, 5}, {"East-West", {&east, &west}, 20, 5}},
                        std::make_unique<FixedTiming>());

    c.start();                 // t=0  NS green 30s
    c.tick(60);                // NS yellow at 30, EW green at 35, EW yellow at 55, NS green at 60

    c.phase(1).waitingCars = 10;
    c.setTiming(std::make_unique<AdaptiveTiming>());
    c.tick(35);                // NS green 30 -> yellow at 90 -> EW green at 95 for 20 + 2*10 = 40s

    c.tick(10);                // t=105, EW green
    c.requestEmergency(0);     // ambulance on north-south: EW cut to yellow now
    c.tick(10);                // EW red at 110, NS green

    for (auto& e : c.events()) std::cout << e << "\n";
    bool ok = c.violations() == 0 && north.color() == Color::Green && east.color() == Color::Red;
    std::cout << (ok ? "no conflicting greens, all checks passed" : "CHECK FAILED") << "\n";
    return ok ? 0 : 1;
}
```

Output:
```text
t=0  North-South GREEN for 30s
t=30  North-South YELLOW for 5s
t=35  North-South RED
t=35  East-West GREEN for 20s
t=55  East-West YELLOW for 5s
t=60  East-West RED
t=60  North-South GREEN for 30s
t=90  North-South YELLOW for 5s
t=95  North-South RED
t=95  East-West GREEN for 40s
t=105  emergency request for North-South
t=105  East-West YELLOW for 5s
t=110  East-West RED
t=110  North-South GREEN for 30s
no conflicting greens, all checks passed
```

## Interview Questions

> [!question]- How would you add pedestrian crossing signals?
> Make pedestrian signals observers of the phase changes: show WALK while the parallel vehicle phase is green, flashing DON'T WALK during yellow, DON'T WALK otherwise. A push button can register a request that the timing strategy uses to guarantee a minimum green.

> [!question]- How would you add a protected left-turn arrow?
> Add a separate phase (e.g. North-South left turns) between the existing ones, with its own lights in the arrow state, and extend the safety check with an explicit conflict matrix instead of 'one non-red phase at a time'.

> [!question]- What should happen if the controller detects a fault?
> Fail safe: switch every light to flashing red (all-way stop), log the fault, and alert operators. That's another state (FlashingRedState) the State pattern absorbs without changing the others.

---
[[lld-050-traffic-signal-system-design|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-052-vending-machine-design|Next →]]
