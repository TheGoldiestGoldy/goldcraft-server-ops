#!/usr/bin/env python3
"""Static security checks for the Goldcraft same-origin dashboard."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


failures: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        failures.append(message)


app = read("site/app.js")
index = read("site/index.html")
worker = read("site/sw.js")
control_state = read("site/control-state.js")
state_tests = read("tools/test_console_state.js")
bridge = read("automation/bridge.py")

private_host = re.compile(r"\.ts\.net", re.IGNORECASE)
home_path = re.compile(r"/home/[A-Za-z0-9._-]+")
for relative, content in (
    ("site/app.js", app),
    ("site/index.html", index),
    ("site/styles.css", read("site/styles.css")),
    ("site/sw.js", worker),
    ("automation/bridge.py", bridge),
    ("README.md", read("README.md")),
    ("docs/joining.md", read("docs/joining.md")),
):
    require(not private_host.search(content), f"{relative}: private tunnel hostname detected")
    require(not home_path.search(content), f"{relative}: account-specific absolute home path detected")

csp = re.search(r'http-equiv="Content-Security-Policy"\s+content="([^"]+)"', index)
require(csp is not None, "index.html: CSP meta policy missing")
if csp:
    require("connect-src 'self'" in csp.group(1), "index.html: API must be same-origin")
    require(re.search(r"connect-src[^;]*https?://", csp.group(1)) is None,
            "index.html: external API origin remains in CSP")

require(re.search(r'const API_BASE = (""|window\.location\.origin);', app) is not None,
        "app.js: API base must remain same-origin")
require('adminRequest("/logs?lines=400")' in app, "app.js: owner console log request missing")
control_script_at = index.find('<script src="./control-state.js"')
app_script_at = index.find('<script src="./app.js"')
require(control_script_at >= 0 and app_script_at > control_script_at,
        "index.html: console state helper must load before app.js")
require("const stopGate = window.goldcraftCreateStopGate();" in app,
        "app.js: stop gate must be initialized before controls")
require("function syncStopButtons()" in app and "stopGate.canRequest(" in app,
        "app.js: Admin-tab and console stop controls must use the shared fail-closed state helper")
require('if (stopButton) stopButton.disabled = !enabled;' in app and 'if (consoleStopButton) consoleStopButton.disabled = !enabled;' in app,
        "app.js: both stop controls must share the same state gate")
require('$("#consoleStopButton").disabled = false;' not in app,
        "app.js: log refresh must not unconditionally re-enable the console stop button")
require("await refreshAdmin();" in app and "stopGate.begin(" in app and "stopGate.finish()" in app,
        "app.js: stop controls must refresh actual state and guard in-flight requests")
require("stopRequestPending" not in app, "app.js: pending state must be owned by the shared stop gate")
lock_admin = app.split("function lockAdmin(", 1)[1].split("async function refreshAdmin", 1)[0]
require("stopGate.finish()" not in lock_admin,
        "app.js: authentication lock must not release an unresolved stop request")
console_stop = app.split('$("#consoleStopButton").addEventListener("click", async () => {', 1)[1].split('$("#adminForm")', 1)[0]
require("stopGate.canRequest(" in console_stop and "stopGate.begin(" in console_stop and "stopGate.finish()" in console_stop,
        "app.js: console stop control must acquire and release the same shared gate")
require('const isStop = action === "stop";' in app,
        "app.js: Admin-tab stop action must use the shared in-flight guard")

# Every local asset referenced by the HTML must be served by the bridge's
# explicit static-route map and included in the service-worker static cache.
static_route_block = bridge.split("    def send_static(self, request_path):", 1)[1].split("        filename = allowed.get", 1)[0]
bridge_static_map = dict(
    re.findall(r"""["'](/[^"']+)["']\s*:\s*["']([^"']+)["']""", static_route_block)
)
html_assets = {
    "/" + asset
    for asset in re.findall(r"""(?:src|href)="\./([^"]+)""", index)
}
missing_bridge_assets = sorted(
    asset for asset in html_assets if bridge_static_map.get(asset) != asset.lstrip("/")
)
require(not missing_bridge_assets,
        f"index.html: local assets missing from bridge static routes: {missing_bridge_assets}")
worker_static_block = worker.split("const STATIC = [", 1)[1].split("];", 1)[0]
worker_assets = set(re.findall(r"""["'](\./[^"']+)["']""", worker_static_block))
missing_worker_assets = sorted(
    asset for asset in html_assets if "." + asset not in worker_assets
)
require(not missing_worker_assets,
        f"sw.js: HTML-referenced local assets missing from static cache: {missing_worker_assets}")

require("root.goldcraftCreateStopGate" in control_state and 'serverState === "running"' in control_state and "let pending = false;" in control_state and "pending = true;" in control_state and "pending = false;" in control_state,
        "control-state.js: stop gate must own pending state and require a running server")
require("reauthenticated" in state_tests and "gate.isPending()" in state_tests and "gate.finish()" in state_tests,
        "test_console_state.js: authentication lock and reauthentication must preserve an in-flight stop")

download_block = bridge.split("    def send_download(self, requested):", 1)[1].split("    def send_static", 1)[0]
bridge_downloads = set(re.findall(r'"(goldcraft-[^"]+\.zip)"', download_block))
app_downloads = set(re.findall(r'"/download/(goldcraft-[^"]+\.zip)"', app))
require(bridge_downloads == app_downloads,
        "app.js: browser download allowlist must match the bridge allowlist")
require("function safeDownloadUrl(value)" in app,
        "app.js: download URLs must pass the same-origin allowlist")
require("url.origin !== window.location.origin" in app and "!DOWNLOAD_PATHS.has(url.pathname)" in app,
        "app.js: download URL validation must reject external and unlisted paths")
require("link.href = downloadUrl;" in app and "link.href = API_BASE + item.url" not in app and "link.href = API_BASE + profile.url" not in app,
        "app.js: untrusted inventory URLs must not be assigned directly to links")
require('aria-keyshortcuts="Control+Alt+B"' in index and "event.repeat" in app,
        "dashboard: document the Ctrl+Alt+B fallback and ignore key-repeat toggles")
require("consoleStopButton" in app and "window.confirm(" in app,
        "app.js: graceful-stop confirmation missing")
require("innerHTML" not in app, "app.js: do not inject untrusted log text as HTML")

require('const CACHE = "goldcraft-dashboard-v6"' in worker,
        "sw.js: cache version must invalidate the old dynamic cache")
require("const STATIC_URLS = new Set(" in worker, "sw.js: exact static asset allowlist missing")
require('"./control-state.js"' in worker, "sw.js: console state helper must be cached as a static asset")
require("!STATIC_URLS.has(url.href)" in worker,
        "sw.js: non-static same-origin requests must bypass Cache Storage")
require("cache.put(request, response.clone())" in worker,
        "sw.js: static response caching missing")

require('ThreadingHTTPServer(("127.0.0.1", 8765)' in bridge,
        "bridge.py: listener must remain loopback-only")
require("Access-Control-Allow-Origin" not in bridge,
        "bridge.py: same-origin API must not enable wildcard CORS")
require("def do_OPTIONS" not in bridge,
        "bridge.py: CORS preflight handler should not be present")
require("def authorized(self):" in bridge, "bridge.py: bearer authorization helper missing")
do_get = bridge.split("    def do_GET(self):", 1)[1].split("    def do_POST(self):", 1)[0]
auth_at = do_get.find("if not self.authorized():")
logs_at = do_get.find('if request_path == "/logs":')
require(auth_at >= 0 and logs_at > auth_at,
        "bridge.py: /logs must remain behind bearer authorization")
public_status = bridge.split("def public_status():", 1)[1].split("class Handler", 1)[0]
require('result.pop("pid", None)' in public_status,
        "bridge.py: public status must omit process PID")
require('"port":' not in public_status,
        "bridge.py: public status must omit the server port")
require('self.send_header("Content-Security-Policy"' in bridge,
        "bridge.py: static responses need a CSP header")


stop_state = read("automation/stop_state.py")
stop_state_tests = read("tools/test_bridge_stop_state.py")
require("from stop_state import stop_request_decision" in bridge,
        "bridge.py: graceful-stop endpoint must use the shared idempotency decision")
require("STOP_REQUESTED_PID = None" in bridge and "STOP_REQUESTED_PID = pid" in bridge,
        "bridge.py: pending stop must be associated with the exact JVM process")
require("if pid is not None and STOP_REQUESTED_PID == pid:" in bridge,
        "bridge.py: only the process with a pending stop request may report stopping")
require('if decision == "already_stopping":' in bridge and "self.send_json(202" in bridge,
        "bridge.py: duplicate stop requests must be accepted without sending a second command")
require("def stop_request_decision(" in stop_state and '"already_stopped"' in stop_state and '"already_stopping"' in stop_state,
        "stop_state.py: idempotency decisions must distinguish stopped and stopping processes")
require("duplicate request for the same process" in stop_state_tests and "new process after an earlier stop request" in stop_state_tests,
        "test_bridge_stop_state.py: duplicate and replacement-process cases are required")

if failures:
    for failure in failures:
        print(f"FAIL: {failure}")
    sys.exit(1)
print("Dashboard security checks passed.")
