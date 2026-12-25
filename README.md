<p align="center">
  <a href="https://doofess.github.io/Doofess/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
      <img src="assets/header-light.svg" width="100%" alt="Rotem Grinhut, Tel-Aviv, Israel. Full-stack Developer. Currently looking to make contributions. Israel. Hebrew and English.">
    </picture>
  </a>
</p>

<div align="center">
   <a href="https://www.linkedin.com/in/rotem-grinhut-979547262/"><img src="assets/button-linkedin.svg" height="32" alt="LinkedIn"></a>
  <a href="https://x.com/YOUR_HANDLE"><img src="assets/button-x.svg" height="32" alt="X"></a>
  <a href="https://doofess.github.io/Doofess/"><img src="assets/button-portfolio.svg" height="32" alt="Portfolio"></picture></a>
</div>

<br>
<p  align="center">
 <a href="#/">
  <img src="https://skillicons.dev/icons?i=ts,rust,java,kotlin,electron,tauri,androidstudio,swift,nodejs,docker,vercel,gcp,vitest,postgres&perline=16" />
 </a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/projects-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/projects-light.svg">
    <img src="assets/projects-light.svg" height="72" alt="My Projects">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/Doofess/inwire">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/inwire-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/inwire-light.svg">
      <img src="assets/inwire-light.svg" height="40" alt="Inwire">
    </picture>
  </a>
</p>

<p>This project's main goal is to modernize WireShark. Currently built on the Electron framework but, i'm planning to migrate most of the core mechanics to Rust ( Tauri 2 ) following recent testing i've done with Rust which manages to dissect packets in much faster rates. 100+ Dissectors already been included. </p>

<p align="center"><a href="https://github.com/Doofess/inwire"><img src="assets/geoip-light.png" width="846" alt="Inwire: the map of a capture, with its locations, protocols and busiest routes"></a></p>

<p>The map feature - Uses Geo-IP to place the endpoints from a given capture and rDNS to name them, therefore displaying the busiest routes and the protocol that each route carries the most of. </p> 

---

<p align="center">
  <a href="https://github.com/Doofess/omnichannel-platform">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/gymbro-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/gymbro-light.svg">
      <img src="assets/gymbro-light.svg" height="40" alt="omnichannel-platform">
    </picture>
  </a>
</p>

<p>Line-of-business product, built to run a specific workflow in Israeli Gyms.</p>
<p>Kotlin Native Android App, Electron for Windows and Postgresql backend. A SwiftUI app for iOS is planned.
<p>This platform's goal is elevate the member experience and Trainer to Trainee relations by giving Trainers the tools to manage their schedule more efficiently therefore increasing the amount of sessions per month by 30%.</p> 
<p>Members can see their personal trainer's availability, book sessions and get reminders 24 hours and 2 hours before each one.</p>
<p>Trainers can publish their availability and set default availability, book, move and cancel their trainees' sessions and open a prepared WhatsApp reminder to send them. </p>

<p align="center"><a href="https://github.com/Doofess/omnichannel-platform"><img src="assets/shot-gymbro.png" width="846" alt="GymBro: the staff calendar in the Windows app, in Hebrew, and booking a session in the Android app"></a></p>

---

<p align="center">
  <a href="https://github.com/Doofess/marshell">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/marshell-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/marshell-light.svg">
      <img src="assets/gymbro-light.svg" height="40" alt="Marshell">
    </picture>
  </a>
</p>

Windows app for AI coding-agent CLIs from any vendor. It gives Claude Code, Codex and others a session list with live status, approval cards and searchable history, while each agent stays a plain terminal. A Rust core serves the React UI over a local HTTP and WebSocket API.

<p align="center"><a href="https://github.com/Doofess/marshell"><img src="assets/shot-marshell.png" width="846" alt="Marshell: an agent's permission request shown as a card with Deny and Allow once, next to the agent's terminal"></a></p>

---

<p align="center">
  <a href="https://github.com/Doofess/claude-setup">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/claude-setup-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/claude-setup-light.svg">
      <img src="assets/gymbro-light.svg" height="40" alt="claude-setup">
    </picture>
  </a>
</p>

My coding-agent setup, kept as code. It holds the skills, subagents and hooks behind the workflow described below, and one installer sets up a PC on Windows, macOS, Ubuntu or Debian. By choice it also adds [better-tui](https://github.com/Doofess/better-tui), my Claude Code plugin for the session cards and status bar shown here.

<p align="center"><a href="https://github.com/Doofess/better-tui"><img src="assets/shot-claude-setup.png" width="846" alt="better-tui: the coding agent's session view, modified to show the prompt in a card and an agent run summed up in one line"></a></p>
<p align="center"><a href="https://github.com/Doofess/better-tui"><img src="assets/shot-claude-setup-bar.png" width="753" alt="better-tui: the status bar, with repository, branch, pull request, model, effort and the context meter"></a></p>

---

### My Agentic Workflow

**Plans and passes.** Each larger feature starts as a spec, which is then split into tickets in GitHub Issues. A lead session hands the building to a roster of specialist agents, and separate agents merge the finished branches and run the tests, because an agent's summary of its own work is not proof that the work is correct.

**Review before merge.** A pull request is merged only after a code review of its latest commit, with every finding checked against the code. I wrote a skill and a hook for this, and the hook refuses the merge until that review is recorded.

**Models, cache and context.** The model is matched to the task and usually kept for the whole session, since switching it throws away the prompt cache. Sessions tend to stay on one task, and the context is cleared before anything unrelated so that an old conversation does not pull the model off course.

**Tools per project.** Apart from a small core that every project needs, plugins, MCP servers, language servers and skills are switched on only in the projects that use them, because many of them add to the context on every turn and cost tokens whether they are used or not.

The full setup, including the roster and how to build one for any project, is in [claude-setup](https://github.com/Doofess/claude-setup).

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
