#!/usr/bin/env python3
"""gpt_actions_server.py — stdlib-only HTTP server exposing the skill's scripts
as ChatGPT Custom GPT Actions (see chatgpt/actions-openapi.yaml).
No external dependencies. Never sends credentials anywhere.
Usage: python3 scripts/gpt_actions_server.py [port]   (default 8787)
Endpoints:
  GET  /doctor   -> run doctor.sh, return output
  POST /plan     -> run plan.py on the posted project-plan.md
  POST /tts      -> run tts.mjs (needs script.json in the project dir)
  POST /render   -> run render.py
  POST /check    -> run check.mjs + qa.py
  POST /publish  -> run publish.py
  GET  /trends   -> return references/trends.md (tail)
  POST /edit     -> run edit_agent.py with {"instruction": "..."}
  GET  /status   -> project.json status + file existence
"""
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8787


def run(cmd, timeout=600):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return {"ok": r.returncode == 0, "code": r.returncode,
            "stdout": r.stdout[-4000:], "stderr": r.stderr[-2000:]}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self):
        n = int(self.headers.get("Content-Length", 0) or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def do_GET(self):
        if self.path == "/doctor":
            self._json(run(["bash", "scripts/doctor.sh"]))
        elif self.path == "/trends":
            p = Path("references/trends.md")
            tail = p.read_text(encoding="utf-8")[-4000:] if p.exists() else ""
            self._json({"ok": True, "trends": tail})
        elif self.path == "/status":
            proj = json.loads(Path("project.json").read_text(encoding="utf-8")) if Path("project.json").exists() else {}
            self._json({"ok": True, "status": proj.get("status", "no project"),
                        "files": {f: Path(f).exists() for f in
                                  ["script.json", "work/timeline.json", "out/final.mp4",
                                   "work/qa-report.md", "out/publish/publish-checklist.md"]}})
        else:
            self._json({"ok": False, "error": "unknown route"}, 404)

    def do_POST(self):
        body = self._body()
        if self.path == "/plan":
            Path("project-plan.md").write_text(body.get("plan", ""), encoding="utf-8")
            self._json(run([sys.executable, "scripts/plan.py"]))
        elif self.path == "/tts":
            self._json(run(["node", "scripts/tts.mjs"], timeout=900))
        elif self.path == "/render":
            self._json(run([sys.executable, "scripts/render.py"], timeout=1200))
        elif self.path == "/check":
            a = run(["node", "scripts/check.mjs"], timeout=600)
            b = run([sys.executable, "scripts/qa.py"], timeout=600)
            self._json({"ok": a["ok"] and b["ok"], "check": a, "qa": b})
        elif self.path == "/publish":
            self._json(run([sys.executable, "scripts/publish.py"]))
        elif self.path == "/edit":
            instr = body.get("instruction", "")
            if not instr:
                self._json({"ok": False, "error": "instruction required"}, 400)
            else:
                self._json(run([sys.executable, "scripts/edit_agent.py", instr]))
        else:
            self._json({"ok": False, "error": "unknown route"}, 404)


if __name__ == "__main__":
    print(f"actions server on http://127.0.0.1:{PORT} (local only — put it behind your own auth for remote use)")
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
