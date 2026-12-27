<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/logo-dark.svg">
    <img src="docs/images/logo-light.svg" width="420" alt="Claude Session Board">
  </picture>
</p>
<p align="center">
  <b>Every Claude desktop app session on one page — and an alert when one needs you.</b><br>
  See what is waiting, what failed and what finished, with the question each session asked.
</p>
<p align="center">
  <b>English</b> ·
  <a href="docs/README.ko.md">한국어</a> ·
  <a href="docs/README.ja.md">日本語</a> ·
  <a href="docs/README.zh-CN.md">简体中文</a>
</p>
<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="docs/guide.md">Guide</a> ·
  <a href="docs/guide.md#privacy-and-safety">Privacy and safety</a>
</p>
<p align="center"><img src="docs/images/hero.en.png" width="860" alt="Illustration: the board with made-up sessions and an alert for one that is waiting"></p>

## What you see

| | |
| --- | --- |
| **Waiting for you** | A question or approval is blocking the session |
| **Failed** | The last turn ended in an error |
| **Next decision** | Work is done and a next step is offered |
| **New results** | Finished, not opened yet |
| **Working** | Busy right now |

Each card shows the question, a short recap, the suggested choices and an **Open session** link. Scheduled tasks are folded into one card each.

## Quick start

Windows 10 or 11, the Claude desktop app (Code tab) and [Python](https://www.python.org/downloads/windows/) 3.8 or newer. No packages to install.

```powershell
git clone https://github.com/kh22l22/claude-session-board.git
cd claude-session-board
.\start.cmd
```

The board opens at http://localhost:8787. Press **Turn on alerts** and keep the tab open. Run `stop.cmd` to stop it.

No git? Use **Code → Download ZIP**, unpack it and double-click `start.cmd`.

Just want to look? `python board.py --demo` shows made-up sessions.

## Before you use it

- **Unofficial formats.** It reads files the app writes for itself. An app update can break it.
- **View only.** You answer in the app; the board never approves or sends anything.
- **Stays on your PC.** It listens on `127.0.0.1`, makes no network requests and changes no app files. It has no password, so do not use it on a shared PC.
- **Early version.** Tried on one Windows 11 PC. Alert pop-ups, the Open session jump and the pending-approval state have not been confirmed on a real session yet. [Reports](https://github.com/kh22l22/claude-session-board/issues) are welcome.

## License

[MIT](LICENSE)

<sub>Claude is a trademark of Anthropic. This project is not made or endorsed by Anthropic.</sub>
