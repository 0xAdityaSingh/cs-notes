---
course: OOPs
kind: practice
module: 3
module_name: "Advance OOPS features"
order: 20
title: "Practice (Interfaces)"
difficulty: Core
tags: [oops, oops-module-3, practice]
status: todo
---
# Practice (Interfaces)

<span class="badge core">Core</span> <span class="badge topic">Practice</span> <span class="badge topic">Module 3: Advance OOPS features</span>

> [!abstract] Problem
> Build a small notification system with interfaces.
>
> - Interface `Notifier` with `String send(String user, String msg)` and a **default** method `String sendAll(List<String> users, String msg)` that calls `send` for each user and joins the results with `" | "`.
> - Implement `EmailNotifier` (returns `"email to <user>: <msg>"`) and `SmsNotifier` (returns `"sms to <user>: <msg>"`, and cuts `msg` to its first 10 characters).
> - In `main`, call `sendAll(["ana", "raj"], "Your order has shipped")` on each notifier and print the results, one line per notifier.

## Expected Output

```text
email to ana: Your order has shipped | email to raj: Your order has shipped
sms to ana: Your order | sms to raj: Your order
```

## Hints

> [!tip]- Hint 1
> `sendAll` only needs `send`, so it can be written once as a default method and every implementation gets it for free.

> [!tip]- Hint 2
> `"Your order has shipped".substring(0, 10)` is `"Your order"`; guard with `Math.min(10, msg.length())` for short messages.

## Approach

> [!note]- Approach
> The interface owns the shared loop (`sendAll`) as a default method; each implementation only writes the one channel-specific method. `main` holds both notifiers as `Notifier`, so adding a new channel (push, WhatsApp) needs no change to calling code.
>
> In C++, the default method becomes a non-pure virtual function in the abstract base.

## Solution

> [!success]- Java
> ```java
> import java.util.ArrayList;
> import java.util.List;
>
> interface Notifier {
>     String send(String user, String msg);
>
>     default String sendAll(List<String> users, String msg) {
>         List<String> parts = new ArrayList<>();
>         for (String u : users) parts.add(send(u, msg));
>         return String.join(" | ", parts);
>     }
> }
>
> class EmailNotifier implements Notifier {
>     public String send(String user, String msg) { return "email to " + user + ": " + msg; }
> }
>
> class SmsNotifier implements Notifier {
>     public String send(String user, String msg) {
>         return "sms to " + user + ": " + msg.substring(0, Math.min(10, msg.length()));
>     }
> }
>
> public class Main {
>     public static void main(String[] args) {
>         List<Notifier> notifiers = List.of(new EmailNotifier(), new SmsNotifier());
>         List<String> users = List.of("ana", "raj");
>         for (Notifier n : notifiers)
>             System.out.println(n.sendAll(users, "Your order has shipped"));
>     }
> }
> ```

> [!success]- C++
> ```cpp
> #include <iostream>
> #include <memory>
> #include <string>
> #include <vector>
>
> struct Notifier {
>     virtual ~Notifier() = default;
>     virtual std::string send(const std::string& user, const std::string& msg) const = 0;
>
>     virtual std::string sendAll(const std::vector<std::string>& users, const std::string& msg) const {
>         std::string out;
>         for (size_t i = 0; i < users.size(); i++) {
>             if (i) out += " | ";
>             out += send(users[i], msg);
>         }
>         return out;
>     }
> };
>
> struct EmailNotifier : Notifier {
>     std::string send(const std::string& user, const std::string& msg) const override {
>         return "email to " + user + ": " + msg;
>     }
> };
>
> struct SmsNotifier : Notifier {
>     std::string send(const std::string& user, const std::string& msg) const override {
>         return "sms to " + user + ": " + msg.substr(0, 10);
>     }
> };
>
> int main() {
>     std::vector<std::unique_ptr<Notifier>> notifiers;
>     notifiers.push_back(std::make_unique<EmailNotifier>());
>     notifiers.push_back(std::make_unique<SmsNotifier>());
>     std::vector<std::string> users = {"ana", "raj"};
>     for (const auto& n : notifiers)
>         std::cout << n->sendAll(users, "Your order has shipped") << '\n';
> }
> ```

---
[[oops-019-interfaces|← Prev]] · [[00-oops-index|OOPs]] · [[oops-021-static-keyword|Next →]]
