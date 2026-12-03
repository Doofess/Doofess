<p>
<a href="https://doofess.github.io/Doofess/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
    <img src="assets/header-light.svg" width="846" alt="Rotem Grinhut, Tel-Aviv, Israel. Full-stack Developer. Currently looking to make contributions. Israel. Hebrew and English.">
  </picture>
</a>
  
  <a href="https://doofess.github.io/Doofess/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-portfolio-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/button-portfolio-light.svg"><img src="assets/button-portfolio-light.svg" height="32" alt="Portfolio"></picture></a>
  <a href="https://www.linkedin.com/in/rotem-grinhut-979547262/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-linkedin-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/button-linkedin-light.svg"><img src="assets/button-linkedin-light.svg" height="32" alt="LinkedIn"></picture></a>
  <a href="https://x.com/Rotemgr"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-x-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/button-x-light.svg"><img src="assets/button-x-light.svg" height="32" alt="X"></picture></a>
</p>

### Tech Stack
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=for-the-badge&logo=kotlin&logoColor=white)
![Electron](https://img.shields.io/badge/Electron-2B2E3A?style=for-the-badge&logo=electron&logoColor=9FEAF9)
![Tauri 2](https://img.shields.io/badge/Tauri%202-0F0F0F?style=for-the-badge&logo=tauri&logoColor=24C8D8)
![Jetpack Compose](https://img.shields.io/badge/Jetpack%20Compose-4285F4?style=for-the-badge&logo=jetpackcompose&logoColor=white)
![SwiftUI](https://img.shields.io/badge/SwiftUI-F05138?style=for-the-badge&logo=swift&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
![Vitest](https://img.shields.io/badge/Vitest-6E9F18?style=for-the-badge&logo=vitest&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![REST APIs](https://img.shields.io/badge/REST%20APIs-009688?style=for-the-badge&logo=json&logoColor=white)
![GraphQL](https://img.shields.io/badge/GraphQL-E10098?style=for-the-badge&logo=graphql&logoColor=white)
## Projects

### Inwire

This project's main goal is to modernize WireShark. Currently built on the Electron framework but, i'm planning to migrate most of the core mechanics to Rust ( Tauri 2 ) following recent testing i've done with Rust which manages to parse packets in much faster rates. 100+ Dissectors already been included. 
The map feature - Uses rDNS to record endpoints from a given capture therefore displaying the route and protocol that a specific endpoint has sent the most of. 

<p><a href="https://github.com/Doofess/inwire"><img src="assets/shot-inwire.png" width="846" alt="Inwire: the packet list during a capture, and the decoded layers and raw bytes of the selected frame"></a></p>

Built with Electron, React, TypeScript and Rust. [Repository](https://github.com/Doofess/inwire) · [How it works (PDF)](https://github.com/Doofess/inwire/blob/main/docs/how-inwire-works.pdf)

### GymBro

Appointment booking system for gyms, Hebrew first and right to left: an Android app for members and staff, a Windows app for staff, one API. Postgres refuses a double booking with an exclusion constraint, and a concurrency test proves it. The source is private; the repository documents the system.

<p><a href="https://github.com/Doofess/gymbro"><img src="assets/shot-gymbro.png" width="846" alt="GymBro: the staff calendar in the Windows app, in Hebrew, and booking a session in the Android app"></a></p>

Built with TypeScript, Kotlin, PostgreSQL, Electron and React. [Architecture and screenshots](https://github.com/Doofess/gymbro)

### Marshell

Windows app for AI coding-agent CLIs from any vendor. It gives Claude Code, Codex and others a session list with live status, approval cards and searchable history, while each agent stays a plain terminal. A Rust core serves the React UI over a local HTTP and WebSocket API.

<p><a href="https://github.com/Doofess/marshell"><img src="assets/shot-marshell.png" width="846" alt="Marshell: an agent's permission request shown as a card with Deny and Allow once, next to the agent's terminal"></a></p>

Built with Tauri 2, Rust, React and TypeScript. [Repository](https://github.com/Doofess/marshell) · [Alpha release](https://github.com/Doofess/marshell/releases/tag/v0.1.0-alpha.1)

### claude-setup

My coding-agent setup, kept as code. It holds the skills, subagents and hooks behind the workflow described below, and one installer makes every Windows PC the same.

<p><a href="https://github.com/Doofess/claude-setup"><img src="assets/shot-claude-setup.png" width="846" alt="claude-setup: the coding agent's session view, modified to show the prompt in a card and an agent run summed up in one line"></a></p>
<p><a href="https://github.com/Doofess/claude-setup"><img src="assets/shot-claude-setup-bar.png" width="753" alt="claude-setup: the status bar, with repository, branch, pull request, model, effort and the context meter"></a></p>

Built with Python, PowerShell and TypeScript. [Repository](https://github.com/Doofess/claude-setup)

## How I work with agents

**Plans and passes.** Each feature starts as a short spec and a step-by-step plan in .md files. A main session usually hands the larger steps to subagents and runs the tests itself after each one, because an agent's summary of its own work is not proof that the work is correct.

**Review before merge.** A pull request is merged only after a code review of its latest commit, with every finding checked against the code. I wrote a skill and a hook for this, and the hook refuses the merge until that review is recorded.

**Models, cache and context.** The model is matched to the task and usually kept for the whole session, since switching it throws away the prompt cache. Sessions tend to stay on one task, and the context is cleared before anything unrelated so that an old conversation does not pull the model off course.

**Tools per project.** Apart from a small core that every project needs, plugins, MCP servers, language servers and skills are switched on only in the projects that use them, because many of them add to the context on every turn and cost tokens whether they are used or not.

The full write-up, including the two subagents I wrote and why, is on the [portfolio page](https://doofess.github.io/Doofess/#work).

## What I build with

**Interface:** React, TypeScript, Vite, Tailwind CSS<br>
**Desktop and mobile:** Electron, Tauri 2, Kotlin, Jetpack Compose<br>
**Services and data:** Rust, Node.js, PostgreSQL, Supabase, SQLite<br>
**Tooling:** GitHub Actions, Vitest, Playwright, Python, PowerShell

## Activity

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=Doofess&background=0D1117&border=3D444D&stroke=3D444D&ring=4493F8&fire=4493F8&currStreakNum=F0F6FC&sideNums=F0F6FC&currStreakLabel=9198A1&sideLabels=9198A1&dates=9198A1&border_radius=6&disable_animations=true">
    <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=Doofess&background=FFFFFF&border=D1D9E0&stroke=D1D9E0&ring=0969DA&fire=0969DA&currStreakNum=1F2328&sideNums=1F2328&currStreakLabel=59636E&sideLabels=59636E&dates=59636E&border_radius=6&disable_animations=true">
    <img src="https://streak-stats.demolab.com?user=Doofess&background=FFFFFF&border=D1D9E0&stroke=D1D9E0&ring=0969DA&fire=0969DA&currStreakNum=1F2328&sideNums=1F2328&currStreakLabel=59636E&sideLabels=59636E&dates=59636E&border_radius=6&disable_animations=true" width="53.5%" alt="Total contributions, current streak and longest streak">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Doofess&layout=compact&langs_count=6&card_width=350&bg_color=0D1117&title_color=F0F6FC&text_color=9198A1&border_color=3D444D&border_radius=6&custom_title=Languages%20in%20public%20repos&disable_animations=true">
    <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Doofess&layout=compact&langs_count=6&card_width=350&bg_color=FFFFFF&title_color=1F2328&text_color=59636E&border_color=D1D9E0&border_radius=6&custom_title=Languages%20in%20public%20repos&disable_animations=true">
    <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Doofess&layout=compact&langs_count=6&card_width=350&bg_color=FFFFFF&title_color=1F2328&text_color=59636E&border_color=D1D9E0&border_radius=6&custom_title=Languages%20in%20public%20repos&disable_animations=true" width="44.5%" alt="Languages in my public repositories">
  </picture>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=Doofess&bg_color=0D1117&color=9198A1&line=4493F8&point=F0F6FC&area=true&area_color=4493F8&title_color=F0F6FC&radius=6&hide_border=true&custom_title=Contributions%2C%20last%2031%20days">
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-activity-graph.vercel.app/graph?username=Doofess&bg_color=FFFFFF&color=59636E&line=0969DA&point=1F2328&area=true&area_color=0969DA&title_color=1F2328&radius=6&hide_border=true&custom_title=Contributions%2C%20last%2031%20days">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=Doofess&bg_color=FFFFFF&color=59636E&line=0969DA&point=1F2328&area=true&area_color=0969DA&title_color=1F2328&radius=6&hide_border=true&custom_title=Contributions%2C%20last%2031%20days" width="100%" alt="Contributions over the last 31 days">
</picture>
</p>

## Contact

[LinkedIn](https://www.linkedin.com/in/rotem-grinhut-979547262/). Hebrew and English. The [portfolio page](https://doofess.github.io/Doofess/) has more on each project.
