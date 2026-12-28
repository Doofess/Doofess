<p align="center">
  <a href="https://doofess.github.io/Doofess/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
      <img src="assets/header-light.svg" width="100%" alt="Rotem Grinhut. Full-stack Developer. Currently looking to make contributions.">
    </picture>
  </a>
</p>

<div align="center">
  <a href="https://www.linkedin.com/in/rotem-grinhut-979547262/"><img src="assets/button-linkedin.svg" height="32" alt="LinkedIn"></a>
  <a href="https://x.com/Rotemgr"><img src="assets/button-x.svg" height="32" alt="X"></a>
  <a href="https://doofess.github.io/Doofess/"><img src="assets/button-portfolio.svg" height="32" alt="Portfolio"></a>
</div>

<br>

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,react,rust,java,kotlin,electron,tauri,androidstudio,nodejs,docker,vercel,gcp,vitest,postgres&perline=16" alt="TypeScript, React, Rust, Java, Kotlin, Electron, Tauri, Android Studio, Node.js, Docker, Vercel, Google Cloud, Vitest, PostgreSQL">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/projects-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/projects-light.svg">
    <img src="assets/projects-light.svg" height="72" alt="My Projects">
  </picture>
</p>

Five projects, all open source. In each one I make the design and architecture choices and every UI decision, review the code, test it by hand and write some of it myself.

<p align="center">
  <a href="https://github.com/Doofess/inwire">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/inwire-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/inwire-light.svg">
      <img src="assets/inwire-light.svg" height="40" alt="Inwire">
    </picture>
  </a>
</p>

A packet analyzer for Windows. The goal: modernize Wireshark's GUI and core mechanics.

- **Names the Program** – `inwire.process.name == "powershell.exe"` shows only that program's packets.
- **Catches Up From Disk** – I replayed 2,928,104 frames into the app, faster than the view could follow. Every one arrived.
- **Knows Your Filters** – Wireshark's field names and pcap files work here too. 142 dissected layers, from Ethernet to QUIC.
- **Moving to Rust** – the capture service is Rust today. Most of the core is next, on Tauri 2. In my tests, Rust parsed packets at a much faster rate.

Built with Electron, React, TypeScript and Rust.

The capture view, with the packet list, the decoded layers and the raw bytes:

<p align="center">
  <a href="https://github.com/Doofess/inwire">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/capture-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/capture-light.png">
      <img src="assets/capture-light.png" width="846" alt="Inwire: the packet list of a capture, with the decoded layers and the raw bytes of one frame. Private addresses are blurred.">
    </picture>
  </a>
</p>

The Map shows where your traffic goes. Geo-IP places each address, rDNS names it, and each route takes the colour of the protocol it carries most:

<p align="center"><a href="https://github.com/Doofess/inwire"><img src="assets/geoip-light.png" width="846" alt="Inwire: the map of a capture, with its locations, protocols and busiest routes"></a></p>

---

<p align="center">
  <a href="https://github.com/Doofess/omnichannel-platform">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/omnichannel-platform-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/omnichannel-platform-light.svg">
      <img src="assets/omnichannel-platform-light.svg" height="40" alt="omnichannel-platform">
    </picture>
  </a>
</p>

Appointment booking for Israeli gyms. Members book their trainer from the phone. Staff run the calendar on Android and Windows.

- **No Double-Booked Trainers** – two members tap the same time at the same moment. One gets the session, the other keeps their credit. PostgreSQL makes the call.
- **Self Booking** – trainers publish their free windows. Members book them, and get reminders 24 hours and 2 hours before.
- **Tested on Every Pull Request** – more than 11,000 automated tests. The database and API tests run on a real PostgreSQL.

Built with Kotlin, Jetpack Compose, Electron, React, TypeScript and PostgreSQL. In development, with a first pilot planned at a real branch. An iOS app in SwiftUI is planned.

The staff calendar on Windows, in Hebrew, and a member booking a session on Android:

<p align="center"><a href="https://github.com/Doofess/omnichannel-platform"><img src="assets/shot-omnichannel-platform.png" width="846" alt="omnichannel-platform: the staff calendar in the Windows app, in Hebrew, and booking a session in the Android app"></a></p>

---

<p align="center">
  <a href="https://github.com/Doofess/stackade">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/stackade-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/stackade-light.svg">
      <img src="assets/stackade-light.svg" height="40" alt="StackADE">
    </picture>
  </a>
</p>

An ADE (Agentic Development Environment): a Terminal made for running harnesses. Claude Code, Codex CLI and Antigravity each run in a tab, and StackADE tells you which one needs you.

- **Never Hunt for the One Waiting on You** – every session shows Working, Needs you or Done in the sidebar.
- **Your Agents Can Use It Too** – StackADE has its own CLI, so Claude Code can hand work to Codex CLI. You read the prompt and press Enter.
- **Almost No Cost** – 50 MB passes through the Rust core in 1.63 s, against 1.58 s in raw ConPTY.

Built with Rust, Tauri 2, React and TypeScript. In alpha, for Windows 11.

Five Claude Code sessions in the sidebar, one at work with its subagents, and the Side Pane on its files:

<p align="center">
  <a href="https://github.com/Doofess/stackade">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/shot-marshell-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/shot-marshell-light.png">
      <img src="assets/shot-marshell-light.png" width="846" alt="StackADE with five Claude Code sessions in the sidebar, four done and one waiting for its subagents. The Side Pane shows the file tree with main.rs open.">
    </picture>
  </a>
</p>

---

<p align="center">
  <a href="https://github.com/Doofess/better-tui">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/better-tui-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/better-tui-light.svg">
      <img src="assets/better-tui-light.svg" height="40" alt="better-tui">
    </picture>
  </a>
</p>

A Claude Code plugin that displays more information in the session and gives the whole terminal window better, more intuitive visuals. A long session becomes easier to scan.

- **See the Limit Before You Hit It** – meters in the status bar show how full the context is and how much of your plan is used.
- **Find Any Prompt in a Long Session** – each one is a coloured card with the time you sent it.
- **Know What Each Subagent Is Doing** – one row shows its model, effort, current step, time and tokens.

Built with TypeScript, on Claude Code's mod API.

A session with better-tui, with the prompt card at the top and the status bar at the bottom:

<p align="center">
  <a href="https://github.com/Doofess/better-tui">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/shot-better-tui-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/shot-better-tui-light.png">
      <img src="assets/shot-better-tui-light.png" width="846" alt="better-tui: a prompt in a card with the time it was sent, a subagent on one row, and the status bar with the model, effort, context meter, plan meter, cost and session time">
    </picture>
  </a>
</p>

Subagents at work in a real session, one live row each:

<p align="center"><a href="https://github.com/Doofess/better-tui"><img src="assets/shot-better-tui-subagents.png" width="846" alt="better-tui: the status bar with the context meter at 74%, and five subagents, one row each, with the name, model, effort, current step, time and tokens"></a></p>

---

<p align="center">
  <a href="https://github.com/Doofess/claude-setup">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/claude-setup-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/claude-setup-light.svg">
      <img src="assets/claude-setup-light.svg" height="40" alt="claude-setup">
    </picture>
  </a>
</p>

My Claude Code setup for work that is too big for one session. You agree on the plan with a Lead Session. A Roster of specialist agents builds it, checks it and gets it merged.

An LLM is steel. Shape it into an axe and it's at its best cutting trees. This repo is how I shape it.

- **Focused Context** – each agent gets one job and loads only what that job needs. Stack traces and failed test runs stay with the agent that made them.
- **The Right Model for Each Job** – a strong model writes the code. A test run goes to a small, cheap one.
- **Proven on Itself** – I build this repo with it. Its new installer for Windows, macOS and Linux was 26 tickets, merged 25 hours after they were filed.

Built with Python and PowerShell.

### My Agentic Workflow

1. **Agree on the plan.** The Lead questions me, round by round, until we both mean the same thing.
2. **Split it into tickets.** Each ticket fits one agent. When the work splits, three to four run at once.
3. **Build, test first.** Each builder gets its own git worktree, so parallel agents stay out of each other's way.
4. **Let someone else check it.** Verifiers run it. Two code reviews read the pull request, and every finding is checked against the code.
5. **Pass the Merge Gate.** It refuses the Lead's merge until a review is on record. Push one more commit, and it refuses again.

How to build a Roster for any project: [claude-setup](https://github.com/Doofess/claude-setup#build-a-roster-for-any-project).

## Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/streak-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/streak-light.svg">
    <img src="./assets/streak-light.svg" width="53.5%" alt="Total contributions, current streak and longest streak">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/langs-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/langs-light.svg">
    <img src="./assets/langs-light.svg" width="44.5%" alt="Languages in my public repositories">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/graph-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/graph-light.svg">
    <img src="./assets/graph-light.svg" width="100%" alt="Contributions over the last 31 days">
  </picture>
</p>
