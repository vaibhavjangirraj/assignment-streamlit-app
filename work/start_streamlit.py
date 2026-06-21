from __future__ import annotations

import pathlib
import subprocess
import time
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parents[1]
PYTHON = ROOT / "work" / ".venv" / "Scripts" / "python.exe"
OUT = ROOT / "work" / "streamlit.out.log"
ERR = ROOT / "work" / "streamlit.err.log"

flags = (
    getattr(subprocess, "DETACHED_PROCESS", 0)
    | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    | getattr(subprocess, "CREATE_NO_WINDOW", 0)
)

with OUT.open("ab") as out, ERR.open("ab") as err:
    process = subprocess.Popen(
        [
            str(PYTHON),
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--server.headless",
            "true",
            "--server.port",
            "8501",
            "--browser.gatherUsageStats",
            "false",
        ],
        cwd=str(ROOT),
        stdout=out,
        stderr=err,
        creationflags=flags,
        close_fds=True,
    )

print(f"started pid={process.pid}")

for _ in range(20):
    time.sleep(0.5)
    try:
        with urllib.request.urlopen("http://localhost:8501", timeout=3) as response:
            print(f"HTTP {response.status}")
            break
    except Exception:
        pass
else:
    print("server did not respond within 10 seconds")
    if ERR.exists():
        print(ERR.read_text(errors="ignore")[-4000:])
