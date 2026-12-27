"""Claude Session Board — see every Claude desktop app session on one local web page.

It only reads files the app already writes, and listens on 127.0.0.1 only.
These are undocumented formats, so an app update may break it.

  %APPDATA%/Claude/claude-code-sessions/*/*/local_*.json   summary, question, error per session
  ~/.claude/sessions/<pid>.json                            busy/waiting state of running sessions

  python board.py          serve http://localhost:8787
  python board.py --demo   serve made-up sessions (for trying it out and screenshots)
"""
import ctypes
import glob
import json
import os
import sys
import time
from urllib.parse import parse_qs, urlsplit
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("BOARD_PORT", "8787"))
DAYS = int(os.environ.get("BOARD_DAYS", "14"))
UNREAD_DAYS = 3
HERE = os.path.dirname(os.path.abspath(__file__))
DEMO = "--demo" in sys.argv


def record_patterns():
    """The app's data folder depends on how it was installed. BOARD_CLAUDE_DIR overrides it."""
    roots = [os.environ.get("BOARD_CLAUDE_DIR", "")]
    if not roots[0]:
        roots = [os.path.join(os.environ.get("APPDATA", ""), "Claude")]
        roots += glob.glob(os.path.join(os.environ.get("LOCALAPPDATA", ""), "Packages", "Claude_*", "LocalCache", "Roaming", "Claude"))
    return [os.path.join(r, "claude-code-sessions", "*", "*", "local_*.json") for r in roots]


LIVE = os.path.join(os.path.expanduser("~"), ".claude", "sessions", "*.json")

_cache = {}


def load(path):
    """Re-read only when mtime changes; keep the previous value while a file is half written."""
    try:
        mtime = os.path.getmtime(path)
        hit = _cache.get(path)
        if hit and hit[0] == mtime:
            return hit[1]
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        _cache[path] = (mtime, data)
        return data
    except (OSError, ValueError):
        return _cache.get(path, (0, None))[1]


def alive(pid):
    if os.name != "nt":
        return True
    kernel = ctypes.windll.kernel32
    handle = kernel.OpenProcess(0x1000, False, int(pid))  # query access only
    if not handle:
        return False
    code = ctypes.c_ulong()
    kernel.GetExitCodeProcess(handle, ctypes.byref(code))
    kernel.CloseHandle(handle)
    return code.value == 259  # STILL_ACTIVE


def live_status():
    out = {}
    for path in glob.glob(LIVE):
        d = load(path)
        if d and d.get("hostSessionId") and d.get("pid") and alive(d["pid"]):
            out[d["hostSessionId"]] = d
    return out


def classify(d, proc):
    """Return (state, question, recap, options, notification key)."""
    last = d.get("lastAssistantUuid")
    box = d.get("answerBox") or {}
    if box.get("afterUuid") != last:
        box = {}
    summary = d.get("postTurnSummary") or {}
    if summary.get("summarizes_uuid") != last:
        summary = {}
    wrap = d.get("turnWrapUp") or {}
    standing = d.get("standingAsk") or {}

    recap = box.get("recap") or wrap.get("description") or ""
    if not recap and summary.get("status_category") != "blocked":
        recap = summary.get("status_detail") or d.get("lastTurnReport") or ""
    options = [{"label": a.get("label", ""), "line": a.get("line", "")} for a in box.get("actions") or []]

    status = (proc or {}).get("status")
    if status == "waiting":
        what = (proc or {}).get("waitingFor") or ""
        return "waiting", str(what), recap, [], "proc:%s" % proc.get("statusUpdatedAt")
    if status == "busy":
        return "working", "", recap, [], ""
    if d.get("error"):
        return "failed", str(d["error"]), recap, [], "err:%s" % d.get("errorAt")

    ask = box.get("ask") or wrap.get("needsUser") or ""
    if summary.get("status_category") == "blocked":
        ask = ask or summary.get("needs_action") or summary.get("status_detail") or ""
    blocked = bool(standing) or bool(box.get("blocked")) or bool(summary.get("asks_user"))
    if ask and (blocked or wrap.get("asksUser")):
        return "waiting", ask, recap, options, "ask:%s" % last
    if ask or summary.get("status_category") == "blocked":
        return "decide", ask, recap, options, "ask:%s" % last

    if (d.get("lastActivityAt") or 0) > (d.get("lastFocusedAt") or 0):
        return "unread", "", recap, options, "new:%s" % last
    return "idle", "", recap, options, ""


def folder_name(path):
    name = os.path.basename(str(path or "").rstrip("\\/"))
    return "" if name.startswith("scratch-") else name


def snapshot(days=DAYS, archived=False):
    now = time.time() * 1000
    procs = live_status()
    cards = []
    runs = {}  # runs of each scheduled task
    paths = [p for pattern in record_patterns() for p in glob.glob(pattern)]
    records = [d for d in map(load, paths) if isinstance(d, dict) and d.get("sessionId")]
    skipped = 0
    for d in records:
        if d.get("isArchived") and not archived:
            continue
        at = d.get("lastActivityAt") or 0
        proc = procs.get(d["sessionId"])
        if days and not proc and now - at > days * 86400000:  # days=0 means everything
            continue
        try:
            state, ask, recap, options, key = classify(d, proc)
        except (AttributeError, TypeError, KeyError):  # another app version with a different shape
            skipped += 1
            continue
        # archived sessions never ask for attention
        if d.get("isArchived"):
            state, key = "idle", ""
        # fold away results older than UNREAD_DAYS
        if state == "unread" and now - at > UNREAD_DAYS * 86400000:
            state, key = "idle", ""
        card = {
            "id": d["sessionId"],
            "title": d.get("title") or "",
            "folder": folder_name(d.get("originCwd") or d.get("cwd")),
            "state": state,
            "ask": str(ask)[:600],
            "approval": bool(proc and proc.get("status") == "waiting"),
            "recap": str(recap)[:600],
            "options": options,
            "at": at,
            "key": d["sessionId"] + "|" + key if key else "",
            "scheduled": False,
            "archived": bool(d.get("isArchived")),
            "failedBefore": 0,
        }
        task = d.get("scheduledTaskId")
        if task:
            runs.setdefault(task, []).append(card)
        else:
            cards.append(card)

    # A scheduled task shows its latest run only; older runs stay if they still need attention.
    for items in runs.values():
        items.sort(key=lambda c: -c["at"])
        latest, older = items[0], items[1:]
        latest["scheduled"] = True
        latest["failedBefore"] = sum(c["state"] == "failed" for c in older)
        cards.append(latest)
        for c in older:
            if c["state"] in ("waiting", "working"):
                c["scheduled"] = True
                cards.append(c)

    cards.sort(key=lambda c: -c["at"])
    return {"now": now, "days": days, "scanned": len(records), "skipped": skipped, "cards": cards}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Check Host so a site using DNS rebinding cannot read this server.
        if self.headers.get("Host") not in ("127.0.0.1:%d" % PORT, "localhost:%d" % PORT):
            return self.send_error(403)
        url = urlsplit(self.path)
        if url.path == "/api/sessions":
            query = parse_qs(url.query)
            days = query.get("days", [""])[0]
            days = min(int(days), 36500) if days.isdecimal() else DAYS
            if DEMO:
                import demo
                data = demo.snapshot(query.get("lang", ["en"])[0], days)
            else:
                data = snapshot(days, query.get("archived") == ["1"])
            body = json.dumps(data, ensure_ascii=False).encode("utf-8", "replace")
            kind = "application/json; charset=utf-8"
        elif url.path == "/":
            with open(os.path.join(HERE, "web", "index.html"), "rb") as f:
                body = f.read()
            kind = "text/html; charset=utf-8"
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    allow_reuse_address = False  # keeps a second copy off the same port on Windows


if __name__ == "__main__":
    Server(("127.0.0.1", PORT), Handler).serve_forever()
