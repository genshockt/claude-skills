#!/usr/bin/env python3
"""Type known answers into a tool's real screen and check what it shows.

    python check_tool.py TOOL.html CASES.json
    python check_tool.py TOOL.html CASES.json --break "10.44" "10.54"

The first one runs every case and rule with the internet turned off. The second one plants a bug
by swapping some text in the code, then makes sure the checks notice. The bug only exists in the
copy sent to the browser, so the real file never changes.

Needs Edge or Chrome, and nothing else. See assets/starting-look.cases.json for an example.

CASES.json has these parts.
  cases   Each has a name, a source, what to type, and what to expect. Name a box by its label or
          by a CSS selector like "#flow". Answers are named by selector. The answer has to match
          every digit shown, unless the case has "within_percent" for an outside answer.
  rules   For checking without a known answer. Type something, change something, and say what the
          answer should do, which is "up", "down", "same", or a number to multiply by. The change
          is made without leaving the box, so this also proves it updates as people type.
  press   Optional, for tools too slow to update as people type. It's the button that gets the answer.
  save    Optional, for tools that save. It has the button, and what it says once it has saved.
          This checks that it never says so when saving is blocked, and that the tool still opens
          when what it saved is damaged.
"""
import argparse
import json
import mimetypes
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

TIME_LIMIT_S = 120

# Goes in the top of the tool, so it runs before any of the tool's own code.
WATCHER = """<script>
window.checkErrors = [];
addEventListener('error', e => { if (e.message) checkErrors.push(e.message); });
addEventListener('unhandledrejection', e => checkErrors.push(String(e.reason)));
if (location.search === '?blocked') Storage.prototype.setItem = () => { throw new Error('storage is blocked'); };
</script>"""

RUNNER = """<!doctype html><meta charset="utf-8"><title>Checking</title>
<body><img src="/check/wait"><script>
const problems = [], outside = new Set();
let passed = 0;
const wait = ms => new Promise(done => setTimeout(done, ms));

async function openTool(search = '') {
  document.querySelectorAll('iframe').forEach(old => old.remove());
  const frame = document.createElement('iframe');
  frame.style.cssText = 'width:1280px;height:900px';
  frame.src = TOOL + search;
  const loaded = new Promise(done => frame.onload = done);
  document.body.append(frame);
  await loaded;
  await wait(50);
  return frame.contentWindow;
}

async function openClean(search) {
  localStorage.clear();
  return openTool(search);
}

function find(tool, name) {
  const label = [...tool.document.querySelectorAll('label')].find(l => l.textContent.trim() === name);
  if (label && label.control) return label.control;
  let found = null;
  try { found = tool.document.querySelector(name); } catch { /* a label name isn't always a valid selector */ }
  if (!found) throw new Error(`nothing on the screen is called ${name}`);
  return found;
}

function type(tool, boxes, leaveBox = true) {
  for (const [name, value] of Object.entries(boxes)) {
    const box = find(tool, name);
    box.focus();
    if (box.type === 'checkbox' || box.type === 'radio') {
      if (box.checked !== value) box.click();
    } else {
      if (box.tagName === 'SELECT') {
        const option = [...box.options].find(o => o.text.trim() === value || o.value === value);
        if (!option) throw new Error(`${name} has no choice called ${value}`);
        box.value = option.value;
      } else {
        box.value = value;
      }
      box.dispatchEvent(new tool.Event('input', { bubbles: true }));
      if (leaveBox || box.tagName === 'SELECT') box.dispatchEvent(new tool.Event('change', { bubbles: true }));
    }
    if (leaveBox) {
      box.blur();
      box.dispatchEvent(new tool.Event('blur'));
    }
  }
  if (CHECKS.press) find(tool, CHECKS.press).click();
}

const shown = (tool, name) => {
  const part = find(tool, name);
  return (part.value ?? part.textContent).trim();
};
const toNumber = text => text.trim() === '' ? NaN : Number(text.replace(/,/g, ''));
const lastDigit = text => 10 ** -((text.split('.')[1] || '').length);

function matches(got, want, percent) {
  if (percent === undefined) return got === String(want);
  const answer = toNumber(String(want));
  return Math.abs(toNumber(got) - answer) <= Math.abs(answer) * percent / 100;
}

// Waits a little for tools that don't answer right away.
async function settle(isDone) {
  for (let waited = 0; waited < 2000 && !isDone(); waited += 50) await wait(50);
}

function finish(tool, name, problem) {
  for (const item of tool.performance.getEntriesByType('resource')) {
    if (item.name.startsWith('http') && !item.name.startsWith(location.origin)) outside.add(item.name);
  }
  for (const error of tool.checkErrors) problems.push(`${name}: the page had an error, ${error}`);
  if (problem) problems.push(`${name}: ${problem}`);
  if (!problem && !tool.checkErrors.length) passed++;
}

async function runCase(item) {
  const tool = await openClean();
  type(tool, item.type);
  const wrong = () => Object.entries(item.expect)
    .filter(([name, want]) => !matches(shown(tool, name), want, item.within_percent));
  await settle(() => !wrong().length);
  finish(tool, item.name, wrong()
    .map(([name, want]) => `${name} shows ${shown(tool, name)} and should be ${want}`).join(', '));
}

async function runRule(rule) {
  const tool = await openClean();
  type(tool, rule.type);
  await wait(100);
  const before = shown(tool, rule.answer);
  type(tool, rule.change, false);
  const holds = () => {
    const after = shown(tool, rule.answer), a = toNumber(before), b = toNumber(after);
    if (Number.isNaN(a) || Number.isNaN(b)) return false;
    if (rule.expect === 'up') return b > a;
    if (rule.expect === 'down') return b < a;
    if (rule.expect === 'same') return b === a;
    // Both numbers were rounded for the screen, so allow for that much and no more.
    const rounding = (Math.abs(rule.expect) * lastDigit(before) + lastDigit(after)) / 2;
    return Math.abs(b - a * rule.expect) <= rounding + 1e-9;
  };
  await settle(holds);
  finish(tool, rule.name, holds() ? '' :
    `${rule.answer} went from ${before} to ${shown(tool, rule.answer)}, and should go ${typeof rule.expect === 'number' ? 'to ' + rule.expect + ' times that' : rule.expect}`);
}

async function runSave(save, example) {
  const says = tool => find(tool, save.button).textContent.trim();

  let tool = await openClean();
  type(tool, example.type);
  find(tool, save.button).click();
  await settle(() => says(tool) === save.says);
  const keys = Object.keys(localStorage);
  finish(tool, 'Saving', says(tool) !== save.says ? `the button says ${says(tool)} after saving` :
    keys.length ? '' : 'it says it saved, but nothing was stored');

  keys.forEach(key => localStorage.setItem(key, 'damaged'));
  tool = await openTool();
  finish(tool, 'Opening a damaged save', '');

  tool = await openClean('?blocked');
  type(tool, example.type);
  find(tool, save.button).click();
  await wait(500);
  finish(tool, 'Saving when the browser blocks it',
    says(tool) === save.says ? `the button says ${save.says}, and it didn't save` : '');
}

async function attempt(name, job) {
  try { await job(); } catch (error) { problems.push(`${name}: ${error.message}`); }
}

(async () => {
  for (const item of CHECKS.cases) await attempt(item.name, () => runCase(item));
  for (const rule of CHECKS.rules || []) await attempt(rule.name, () => runRule(rule));
  if (CHECKS.save) await attempt('Saving', () => runSave(CHECKS.save, CHECKS.cases[0]));
  await fetch('/check/results', { method: 'POST', body: JSON.stringify({ passed, problems, outside: [...outside] }) });
})();
</script>"""


def find_browser():
    roots = [os.environ.get(k) for k in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")]
    for tail in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"):
        for root in filter(None, roots):
            if (Path(root) / tail).exists():
                return str(Path(root) / tail)
    for name in ("microsoft-edge", "google-chrome", "chromium", "chromium-browser"):
        if shutil.which(name):
            return shutil.which(name)
    sys.exit("Edge or Chrome is needed to run the checks, and neither was found.")


def make_handler(tool, checks, bug, state):
    def for_script(value):
        return json.dumps(value).replace("</", "<\\/")

    runner = RUNNER.replace("<script>", f"<script>const TOOL = {for_script('/' + tool.name)}, "
                                        f"CHECKS = {for_script(checks)};", 1)

    class Handler(BaseHTTPRequestHandler):
        def send(self, body, kind):
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path = unquote(urlsplit(self.path).path)
            if path == "/check/run":
                return self.send(runner.encode(), "text/html; charset=utf-8")
            if path == "/check/wait":
                # The browser closes once the page finishes loading, so this holds it open.
                state["done"].wait(TIME_LIMIT_S)
                return self.send(b"", "image/png")

            file = (tool.parent / path.lstrip("/")).resolve()
            if not file.is_relative_to(tool.parent) or not file.is_file():
                return self.send_error(404)
            body = file.read_bytes()
            if file.suffix in (".html", ".js", ".mjs"):
                text = body.decode("utf-8")
                if bug and bug[0] in text:
                    text = text.replace(bug[0], bug[1])
                    state["planted"] = True
                if file == tool:
                    text = text.replace("<head>", "<head>" + WATCHER, 1)
                body = text.encode()
            kind = "text/javascript" if file.suffix in (".js", ".mjs") else mimetypes.guess_type(file.name)[0]
            self.send(body, kind or "application/octet-stream")

        def do_POST(self):
            state["results"] = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            self.send(b"", "text/plain")
            state["done"].set()

        def log_message(self, *args):
            pass  # the report at the end is all anyone needs

    return Handler


def run(tool, checks, bug=None):
    state = {"done": threading.Event(), "results": None, "planted": False}
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(tool, checks, bug, state))
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        browser = subprocess.Popen(
            [find_browser(), "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={profile}",
             "--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1", "--dump-dom",
             f"http://127.0.0.1:{server.server_port}/check/run"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        finished = state["done"].wait(TIME_LIMIT_S)
        try:
            browser.wait(10)
        except subprocess.TimeoutExpired:
            browser.kill()
    server.shutdown()
    if not finished:
        sys.exit(f"The checks didn't finish in {TIME_LIMIT_S} seconds, so nothing was proven.")
    return state


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tool", type=Path)
    parser.add_argument("cases", type=Path)
    parser.add_argument("--break", dest="bug", nargs=2, metavar=("OLD", "NEW"))
    args = parser.parse_args()

    tool = args.tool.resolve()
    checks = json.loads(args.cases.read_text(encoding="utf-8"))
    if not checks.get("cases"):
        sys.exit("There are no cases in that file, so there's nothing to check.")
    if "<head>" not in tool.read_text(encoding="utf-8"):
        sys.exit("The tool needs a plain <head> tag, so the checks can watch for errors.")

    state = run(tool, checks, args.bug)
    problems = state["results"]["problems"]

    if args.bug:
        if not state["planted"]:
            sys.exit(f"{args.bug[0]} isn't in the code, so no bug was planted.")
        if not problems:
            sys.exit(f"MISSED. Nothing noticed when {args.bug[0]} became {args.bug[1]}. Add a case that would.")
        print(f"Caught. {args.bug[0]} became {args.bug[1]}, and {len(problems)} check(s) failed. The first was")
        print(f"   {problems[0]}")
        return

    for problem in problems:
        print(f"   FAILED  {problem}")
    for address in state["results"]["outside"]:
        print(f"   NOTE  it tries to load {address}, which won't work with no signal")
    print(f"{state['results']['passed']} passed, {len(problems)} failed.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
