# Guide

[← README](../README.md)

![The board with made-up sessions](images/screenshot.en.png)

## Using the board

- **Tiles** at the top count each state. Click one or more to show just those; **All** resets.
- **Period** (14 days, 30 days, all time) and **Include archived** widen what is listed. Archived sessions appear under Everything else.
- **Search** filters by title, folder, question and recap.
- **Hide** removes a card until the session changes. **Show hidden** brings all back.
- **Alerts** fire for new waiting, failed and next-decision items. Tick **Alert on new results too** for finished work. The tab must stay open.
- **Language** follows your browser. Force one with `?lang=en`, `ko`, `ja` or `zh`.

## Settings

| Environment variable | Default | Meaning |
| --- | --- | --- |
| `BOARD_DAYS` | `14` | Server default when no period is chosen on the page |
| `BOARD_PORT` | `8787` | Port (`start.cmd` and `stop.cmd` assume 8787) |
| `BOARD_CLAUDE_DIR` | auto | The app folder that contains `claude-code-sessions` |

## Troubleshooting

**No cards.** The app stores its data somewhere else on your PC. Find the folder that contains `claude-code-sessions`, then:

```powershell
$env:BOARD_CLAUDE_DIR = "C:\path\to\Claude"; python board.py
```

**No alert pop-ups.** Check the site's notification permission in the browser, and Windows notification settings (including Do not disturb).

**Open session does nothing.** Allow the browser to open the Claude app when it asks.

## Privacy and safety

The server reads these and nothing else:

- `%APPDATA%\Claude\claude-code-sessions\` (or the Microsoft Store package folder): titles, summaries, questions, errors
- `%USERPROFILE%\.claude\sessions\`: whether a running session is busy or waiting

It listens on `127.0.0.1` only, rejects other `Host` headers, and renders session text as plain text. There is no password: other users of the same PC could open the page. Screenshots of your own board contain your session titles and questions, so check them before sharing.

## Code and tests

| File | Role |
| --- | --- |
| `board.py` | Reads the files, decides each session's state, serves the page |
| `web/index.html` | The page: cards, search, alerts, languages |
| `demo.py` | Made-up sessions for `--demo` |
| `tests/test_board.py` | State rules |

```powershell
python -m unittest discover -s tests
```
