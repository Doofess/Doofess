"""Builds the portfolio page: docs/index.html and docs/img/.

    python design/site.py

GitHub Pages serves docs/ at https://doofess.github.io/Doofess/.

Run it on Windows 11: the link preview image is drawn by a headless browser with Segoe UI, and comes out
different with another font.

docs/img belongs to this script. Every file the page uses is written there on each run, and a file the run
did not write is removed at the end, so keep nothing else in that folder.
"""
from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

from PIL import Image

from build import ASSETS, DESIGN, ROOT, SANS, SHOTS, THEMES, TMP, capture, icon_path, optimise

DOCS = ROOT / "docs"
IMG = DOCS / "img"

# A screenshot runs across the page. In a window at least 1060 px wide that is 1012 px, and three phone
# screenshots in a row are 324 px each. The page offers a copy of exactly that width, which a 1x screen
# shows one to one, and a larger one for high-density screens.
FULL = 1012
FULL_SIZES = "(min-width: 1060px) 1012px, calc(100vw - 48px)"
PHONE = 324
PHONE_SIZES = "(min-width: 1060px) 324px, calc(33vw - 30px)"

WRITTEN: set[str] = set()  # the files this run put in docs/img; main() removes the others at the end

# A point is (lead, text): the lead is bold, and `backticks` in the text become code. A picture is
# (file, alt, caption). A file name with {theme} in it names a dark and a light version.
PROJECTS = [
    dict(
        id="inwire", name="Inwire", logo="inwire-logo.svg",
        tagline="A packet analyzer for Windows. The goal: modernize Wireshark's GUI and core mechanics.",
        status="Version 0.5.0, Windows",
        points=[
            ("Names the Program", '`inwire.process.name == "powershell.exe"` shows only that program\'s packets.'),
            ("Catches Up From Disk", "I replayed 2,928,104 frames into the app, faster than the view could follow. Every one arrived."),
            ("Keeps Up at 85,000 Frames a Second", "a later build, the same traffic, on my PC. It was 65,000 until profiling showed each thread building detail trees nobody opened."),
            ("Knows Your Filters", "Wireshark's field names and pcap files work here too. 142 dissected layers, from Ethernet to QUIC."),
            ("No Administrator Rights", "a small Rust service captures. The app that parses untrusted traffic runs as a normal user."),
            ("Moving to Rust", "the capture service is Rust today. Most of the core is next, on Tauri 2. In my tests, Rust parsed packets at a much faster rate."),
        ],
        stack=["Electron", "React", "TypeScript", "Rust", "Npcap"],
        note="In development. No public download yet: it builds from source.",
        links=[("Repository", "https://github.com/Doofess/inwire", True)],
        main=("capture-{theme}.png", "Inwire's capture view: packet list, decoded layers and raw bytes. Private addresses are blurred.", "The capture view: the packet list, the decoded layers and the raw bytes"),
        more=[("geoip-light.png", "Inwire's map of a capture, with its locations, protocols and busiest routes",
               "The Map: Geo-IP places each address, rDNS names it, and each route takes the colour of the protocol it carries most")],
        phones=[],
    ),
    dict(
        id="omnichannel-platform", name="omnichannel-platform", logo=None,
        tagline="Appointment booking for Israeli gyms. Members book their trainer from the phone. Staff run the calendar on Android and Windows.",
        status="In development, first pilot planned",
        points=[
            ("No Double-Booked Trainers", "two members tap the same time at the same moment. One gets the session, the other keeps their credit. PostgreSQL makes the call."),
            ("No Half-Finished Bookings", "the appointment, the session credit and the queued notification commit in one transaction, or none of them do."),
            ("Self Booking", "trainers publish their free windows. Members book them, and get reminders 24 hours and 2 hours before."),
            ("Two Layers of Permissions", "eight staff roles, checked in the API. Row-level security on every table backs them up."),
            ("One Contract, Two Clients", "Zod schemas generate the OpenAPI contract, and the contract generates the Kotlin models."),
            ("Tested on Every Pull Request", "more than 11,000 automated tests. The database and API tests run on a real PostgreSQL."),
        ],
        stack=["Kotlin", "Jetpack Compose", "Electron", "React", "TypeScript", "Hono", "PostgreSQL"],
        note="Not in production, and no real member uses it yet. An iOS app in SwiftUI is planned. The screenshots use made-up data.",
        links=[("Repository", "https://github.com/Doofess/omnichannel-platform", True)],
        main=("omnichannel-windows-calendar.png", "The staff calendar in the Windows app, in Hebrew", "The staff calendar on Windows, in Hebrew"),
        more=[],
        phones=[("omnichannel-android-calendar.png", "The trainer calendar on Android, dark theme"),
                ("omnichannel-android-booking.png", "Booking a session on Android, in English"),
                ("omnichannel-android-booking-he.png", "Booking a session on Android, in Hebrew")],
        phones_caption="The Android app: the trainer calendar, and a member booking a session in English and Hebrew",
    ),
    dict(
        id="stackade", name="StackADE", logo="stackade-icon.svg",
        tagline="An ADE (Agentic Development Environment): a Terminal made for running harnesses. Claude Code, Codex CLI and Antigravity each run in a tab, and StackADE tells you which one needs you.",
        status="Alpha, Windows 11",
        points=[
            ("Never Hunt for the One Waiting on You", "every session shows Working, Needs you or Done in the sidebar."),
            ("Your Agents Can Use It Too", "StackADE has its own CLI, so Claude Code can hand work to Codex CLI. You read the prompt and press Enter."),
            ("Restart Without Losing Your Place", "your tabs come back after a crash or a reboot. One click resumes the session."),
            ("Change Settings Without Fear", "when StackADE changes a harness's config, you can see the exact diff first. Each change is backed up and undoable."),
            ("Almost No Cost", "50 MB passes through the Rust core in 1.63 s, against 1.58 s in raw ConPTY."),
        ],
        stack=["Rust", "Tauri 2", "React", "TypeScript", "xterm.js", "SQLite"],
        note=None,
        links=[("Repository", "https://github.com/Doofess/stackade", True),
               ("Releases", "https://github.com/Doofess/stackade/releases", False)],
        main=("marshell-main-window-{theme}.png",
              "StackADE with five Claude Code sessions in the sidebar, four done and one waiting for its subagents, and the file tree with main.rs open in the Side Pane",
              "Five Claude Code sessions in the sidebar, one at work with its subagents, and the Side Pane on its files"),
        more=[],
        phones=[],
    ),
    dict(
        id="better-tui", name="better-tui", logo=None,
        tagline="A Claude Code plugin that displays more information in the session and gives the whole terminal window better, more intuitive visuals. A long session becomes easier to scan.",
        status="Windows, Linux and macOS",
        points=[
            ("See the Limit Before You Hit It", "meters in the status bar show how full the context is and how much of your plan is used."),
            ("Find Any Prompt in a Long Session", "each one is a coloured card with the time you sent it."),
            ("Know What Each Subagent Is Doing", "one row shows its model, effort, current step, time and tokens."),
            ("Readable on Any Background", "every text colour it picks has 4.5:1 contrast or more, on dark and on light."),
            ("No Extra Process", "the bar began as a script that cost about 44 ms each run. I moved it inside Claude Code, so nothing is launched to draw it."),
        ],
        stack=["TypeScript", "Claude Code's mod API"],
        note="I use it on Windows. On Linux and macOS its tests pass in CI, and no one has used it in a real terminal there yet.",
        links=[("Repository", "https://github.com/Doofess/better-tui", True)],
        main=("better-tui-session-cards-{theme}.png",
              "A prompt in a card with the time it was sent, a subagent on one row, and the status bar with the model, effort, context meter, plan meter, cost and session time",
              "A session with better-tui: the prompt card at the top, the status bar at the bottom"),
        more=[("better-tui-subagents.png",
               "The status bar with the context meter at 74%, and five subagents, one row each, with the name, model, effort, current step, time and tokens",
               "Subagents at work in a real session, one live row each")],
        phones=[],
    ),
    dict(
        id="claude-setup", name="claude-setup", logo=None,
        tagline="My Claude Code setup for work that is too big for one session. You agree on the plan with a Lead Session. A Roster of specialist agents builds it, checks it and gets it merged.",
        status="Windows, macOS and Linux",
        points=[
            ("Focused Context", "each agent gets one job and loads only what that job needs. Stack traces and failed test runs stay with the agent that made them."),
            ("The Right Model for Each Job", "a strong model writes the code. A test run goes to a small, cheap one."),
            ("Mistakes Stopped Early", "builders can't push. The merger can't touch `main`. If an agent's guard can't run, the command is refused."),
            ("A Memory That Lasts", "the Lead keeps a wiki of decisions, findings and lessons. Tomorrow's session picks up from there."),
            ("Proven on Itself", "I build this repo with it. Its new installer for Windows, macOS and Linux was 26 tickets, merged 25 hours after they were filed."),
        ],
        stack=["Python", "PowerShell"],
        note="I use it daily on Windows. A full setup also passed on Ubuntu. macOS is proven in CI only.",
        links=[("Repository", "https://github.com/Doofess/claude-setup", True),
               ("How I work with it", "#work", False)],
        main=None,
        more=[],
        phones=[],
    ),
]

STACK = [
    ("Languages", "TypeScript, Rust, Kotlin, Python, PowerShell"),
    ("Interface", "React, Vite, Tailwind CSS"),
    ("Desktop and mobile", "Electron, Tauri 2, Jetpack Compose"),
    ("Services and data", "Node.js, Hono, PostgreSQL, Supabase, SQLite"),
    ("Tooling", "GitHub Actions, Docker, Vitest, Playwright"),
]


def icon(slug: str) -> str:
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{icon_path(slug)}"/></svg>'


def source(name: str) -> Path:
    """A screenshot in design/shots, or one the README shows as it is, in assets."""
    return SHOTS / name if (SHOTS / name).is_file() else ASSETS / name


def resized(name: str, width: int) -> tuple[str, int]:
    """Puts a screenshot in docs/img, made `width` px wide when it is wider. Returns the file's name and width."""
    src = source(name)
    with Image.open(src) as im:
        if im.width <= width:
            shutil.copyfile(src, IMG / name)
            WRITTEN.add(name)
            return name, im.width
        if im.mode == "P":  # a palette image would be resampled without a filter
            im = im.convert("RGBA")
        small = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    out = f"{src.stem}-{width}{src.suffix}"
    small.save(IMG / out, optimize=True, **({"quality": 90} if src.suffix == ".jpg" else {}))
    WRITTEN.add(out)
    return out, width


def srcset(name: str, width: int, largest: int | None) -> tuple[str, str, int, str]:
    """The copies of a screenshot: the one that is `width` px wide, the largest one, the width of the first,
    and the srcset that offers both."""
    e = html.escape
    one, w = resized(name, width)
    big, bw = resized(name, largest or 10 ** 6)
    return one, big, w, f"img/{e(one)} {w}w, img/{e(big)} {bw}w" if big != one else f"img/{e(one)} {w}w"


def shot(name: str, alt: str, caption: str | None = None, width: int = FULL, sizes: str = FULL_SIZES,
         largest: int | None = None) -> str:
    """A screenshot that links to its largest copy. A 1x screen gets the copy that is `width` px wide.
    The largest copy is the screenshot itself, or `largest` px wide when that is given.
    With {theme} in the name, the page shows the version that matches the reader's theme. The link goes to
    the light one."""
    e = html.escape
    one, big, w, copies = srcset(name.format(theme="light"), width, largest)
    with Image.open(IMG / one) as im:
        h = im.height
    img = (f'<img src="img/{e(one)}" srcset="{copies}" sizes="{sizes}" width="{w}" height="{h}" '
           f'loading="lazy" alt="{e(alt)}">')
    if "{theme}" in name:
        dark = srcset(name.format(theme="dark"), width, largest)[3]
        img = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark}" sizes="{sizes}">'
               f'{img}</picture>')
    out = f'<a class="shot" href="img/{e(big)}">{img}</a>'
    if caption:
        out += f'<p class="caption muted small">{e(caption)}</p>'
    return out


def point(lead: str, text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text))
    return f"<li><strong>{html.escape(lead)}</strong> – {text}</li>"


def project(p: dict) -> str:
    e = html.escape  # every string from PROJECTS is plain text and is escaped here
    logo = ""
    if p["logo"]:
        shutil.copyfile(SHOTS / p["logo"], IMG / p["logo"])
        WRITTEN.add(p["logo"])
        logo = f'<img src="img/{e(p["logo"])}" alt="" width="30" height="30">'
    points = "".join(point(*x) for x in p["points"])
    note = f'<p class="muted small">{e(p["note"])}</p>' if p["note"] else ""
    links = "".join(
        f'<a class="btn{" primary" if primary else ""}" href="{e(url)}" rel="noopener">{e(label)}</a>'
        for label, url, primary in p["links"]
    )
    main_shot = f"\n      {shot(*p['main'])}" if p["main"] else ""
    more = "".join(f'\n      <div class="more">{shot(*x)}</div>' for x in p["more"])
    if p["phones"]:
        phones = "".join(shot(name, alt, None, PHONE, PHONE_SIZES, 2 * PHONE) for name, alt in p["phones"])
        more += (f'\n      <div class="more"><div class="phones">{phones}</div>'
                 f'<p class="caption muted small">{e(p["phones_caption"])}</p></div>')
    return f'''
    <article class="project" id="{p["id"]}" aria-labelledby="{p["id"]}-h">
      <div class="title-row">{logo}<h3 id="{p["id"]}-h">{e(p["name"])}</h3><span class="status muted small">{e(p["status"])}</span></div>
      <p class="tagline">{e(p["tagline"])}</p>{main_shot}
      <div class="project-text">
        <ul class="points">{points}</ul>
        <div class="facts">
          <h4>Built with</h4>
          <p>{e(", ".join(p["stack"]))}</p>
          {note}
          <div class="btns">{links}</div>
        </div>
      </div>{more}
    </article>'''


def stack_html() -> str:
    return "".join(f"      <dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>\n" for k, v in STACK)


def preview_image() -> None:
    """The link preview image, 1200 x 630, in the page's light colours."""
    t = THEMES["light"]
    TMP.mkdir(exist_ok=True)
    page = TMP / "og.html"
    page.write_text(
        f'''<!doctype html><meta charset="utf-8"><style>
html, body {{ margin: 0; width: 1200px; height: 630px; background: {t["page"]}; color: {t["fg"]}; font-family: {SANS}; }}
body {{ display: flex; flex-direction: column; justify-content: center; padding: 0 96px; box-sizing: border-box; }}
h1 {{ font-size: 104px; line-height: 1.05; letter-spacing: -3px; font-weight: 600; margin: 0; }}
p {{ font-size: 40px; color: {t["muted"]}; margin: 22px 0 0; }}
.open {{ font-size: 30px; font-weight: 600; color: {t["fg"]}; margin-top: 56px; display: flex; align-items: center; gap: 18px; }}
.open::before {{ content: ""; width: 16px; height: 16px; border-radius: 50%; background: {t["accent"]}; }}
</style><h1>Rotem Grinhut</h1><p>Full-stack Developer</p>
<p class="open">Currently looking for opportunities</p>''',
        encoding="utf-8",
    )
    capture(page, IMG / "og.png", 1200, 630, scale=1)
    optimise(IMG / "og.png", rgb=True)
    WRITTEN.add("og.png")


def main() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    preview_image()
    page = (DESIGN / "site.template.html").read_text(encoding="utf-8")
    page = page.replace("<!--PROJECTS-->", "".join(project(p) for p in PROJECTS))
    page = page.replace("<!--STACK-->", stack_html())
    page = re.sub(r"<!--ICON:(\w+)-->", lambda m: icon(m.group(1)), page)
    (DOCS / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    # only now, with the page and every image written, remove what an older page left behind
    for old in IMG.iterdir():
        if old.is_file() and old.name not in WRITTEN:
            old.unlink()
    total = sum(f.stat().st_size for f in DOCS.rglob("*") if f.is_file())
    print("docs/index.html", (DOCS / "index.html").stat().st_size // 1024, "KB; docs total", total // 1024, "KB")


if __name__ == "__main__":
    main()
