from __future__ import annotations

import os
import sqlite3
from pathlib import Path

from flask import Flask, render_template_string, request, send_file

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = Path(os.environ.get("NIGHTFALL_STAGE4_DB", BASE_DIR / "chimera.db"))
BIND_HOST = os.environ.get("NIGHTFALL_BIND_HOST", "127.0.0.1")
PORT = int(os.environ.get("NIGHTFALL_STAGE4_PORT", "8004"))
ADMIN_PASSWORD = os.environ.get("CHIMERA_ADMIN_PASSWORD")
STAGE4_FLAG = os.environ.get("NIGHTFALL_STAGE4_FLAG")


def init_db() -> None:
    """Initialize the intentionally vulnerable challenge database."""
    if not ADMIN_PASSWORD:
        raise RuntimeError("Set CHIMERA_ADMIN_PASSWORD in the local environment")
    if not STAGE4_FLAG:
        raise RuntimeError("Set NIGHTFALL_STAGE4_FLAG in the local environment")

    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users(username TEXT, password TEXT)"
        )
        connection.execute("DELETE FROM users")
        connection.execute(
            "INSERT INTO users(username, password) VALUES(?, ?)",
            ("admin", ADMIN_PASSWORD),
        )
        connection.commit()
    finally:
        connection.close()


STYLE = """
<style>
  *{box-sizing:border-box;margin:0;padding:0;}
  body{font-family:ui-monospace,'Consolas',monospace;background:#0a0e14;color:#c9d6e3;
       min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;}
  .box{width:100%;max-width:420px;background:#0d131c;border:1px solid #1b2430;border-radius:14px;padding:38px 32px;
       box-shadow:0 20px 60px rgba(0,0,0,.5);}
  .brand{text-align:center;margin-bottom:26px;}
  .logo{width:56px;height:56px;border-radius:12px;background:#12313a;border:1px solid #1f5a5a;color:#2dd4bf;
        display:flex;align-items:center;justify-content:center;font-size:26px;margin:0 auto 14px;}
  .brand h1{font-size:22px;font-weight:800;color:#e6edf3;letter-spacing:2px;}
  .brand .sub{font-size:12px;color:#5a6b7d;letter-spacing:3px;margin-top:4px;}
  .warn{background:#3a1518;border:1px solid #6b2229;color:#ff6b6b;font-size:11px;padding:8px 12px;
        border-radius:6px;text-align:center;margin-bottom:22px;letter-spacing:1px;}
  label{font-size:12px;color:#5a6b7d;letter-spacing:1px;display:block;margin-bottom:6px;}
  input{width:100%;background:#0e141c;border:1px solid #1f2b38;border-radius:8px;padding:12px 14px;
        color:#e6edf3;font-family:inherit;font-size:14px;margin-bottom:16px;outline:none;transition:.15s;}
  input:focus{border-color:#2dd4bf;box-shadow:0 0 0 3px rgba(45,212,191,.12);}
  button{width:100%;background:#2dd4bf;color:#04241f;border:none;border-radius:8px;padding:13px;
         font-family:inherit;font-weight:700;letter-spacing:2px;cursor:pointer;font-size:14px;transition:.15s;}
  button:hover{background:#5eead4;transform:translateY(-1px);}
  .err{background:#3a1518;border:1px solid #6b2229;color:#ff6b6b;font-size:13px;padding:10px;
       border-radius:6px;text-align:center;margin-bottom:16px;}
  .foot{text-align:center;color:#3a4757;font-size:11px;margin-top:20px;}
  a{color:#2dd4bf;}
  .dash{max-width:640px;text-align:left;}
  .ok{color:#2dd4bf;} .card{background:#0e141c;border:1px solid #1f2b38;border-radius:10px;padding:18px;margin-top:16px;}
  .flag{background:#12313a;border:1px solid #1f5a5a;color:#2dd4bf;padding:12px;border-radius:8px;
        font-size:15px;word-break:break-all;margin:12px 0;}
</style>
"""

LANDING = STYLE + """
<div class="box" style="text-align:center;">
  <div class="logo">◆</div>
  <h1 style="letter-spacing:2px;">CHIMERA</h1>
  <p style="color:#5a6b7d;margin-top:10px;">Command network. Access restricted.</p>
</div>
<!-- staff portal moved to /panel -->
"""

PANEL = STYLE + """
<form class="box" method="post">
  <div class="brand">
    <div class="logo">◆</div>
    <h1>CHIMERA</h1>
    <div class="sub">CONTROL PANEL</div>
  </div>
  <div class="warn">⚠ RESTRICTED — AUTHORIZED OPERATORS ONLY</div>
  {% if msg %}<div class="err">{{msg}}</div>{% endif %}
  <label>OPERATOR ID</label>
  <input name="username" placeholder="username" autocomplete="off">
  <label>ACCESS CODE</label>
  <input name="password" type="password" placeholder="••••••••">
  <button>AUTHENTICATE &rarr;</button>
  <div class="foot">CHIMERA SECURE NODE · session logged</div>
</form>
"""

DASH_TEMPLATE = STYLE + """
<div class="box dash">
  <div class="brand"><div class="logo">◆</div><h1>CONTROL PANEL</h1></div>
  <p class="ok">✔ Access granted. Welcome, operator.</p>
  <div class="card">
    <p><b style="color:#e6edf3;">NIGHTFALL status:</b> <span class="ok">ARMED</span></p>
    <div class="flag">Flag: __STAGE4_FLAG__</div>
    <p>Captured server logs: <a href="/access.log">↓ download access.log</a></p>
  </div>
</div>
"""

DASH = DASH_TEMPLATE.replace("__STAGE4_FLAG__", STAGE4_FLAG or "FLAG_NOT_CONFIGURED")

@app.route("/")
def home():
    return LANDING


@app.route("/panel", methods=["GET", "POST"])
def panel():
    msg = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        connection = sqlite3.connect(DATABASE_PATH)
        try:
            # INTENTIONALLY VULNERABLE for this isolated CTF challenge:
            # user input is concatenated into SQL instead of using parameters.
            query = (
                "SELECT * FROM users WHERE username='%s' AND password='%s'"
                % (username, password)
            )
            row = connection.cursor().execute(query).fetchone()
        except sqlite3.Error:
            row = None
        finally:
            connection.close()
        if row:
            return DASH
        msg = "Authentication failed. Invalid operator credentials."
    return render_template_string(PANEL, msg=msg)


@app.route("/access.log")
def access_log():
    log_path = BASE_DIR / "access.log"
    if not log_path.is_file():
        return "Challenge log artifact is not configured.", 404
    return send_file(log_path, mimetype="text/plain", as_attachment=True)


if __name__ == "__main__":
    init_db()
    app.run(host=BIND_HOST, port=PORT)
