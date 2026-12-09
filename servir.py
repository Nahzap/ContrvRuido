"""Arranque local: usa el .venv de esta carpeta y deja un solo servidor en el puerto 8000."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV_PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
DIST = ROOT / "apps" / "web" / "dist" / "index.html"


def _inside_venv() -> bool:
    return Path(sys.executable).resolve() == VENV_PYTHON.resolve()


def ensure_venv() -> None:
    if not VENV_PYTHON.exists():
        subprocess.check_call([sys.executable, "-m", "venv", str(ROOT / ".venv")])
        subprocess.check_call(
            [str(VENV_PYTHON), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")]
        )
    if not _inside_venv():
        os.execv(str(VENV_PYTHON), [str(VENV_PYTHON), str(Path(__file__).resolve()), *sys.argv[1:]])


def ensure_web() -> None:
    if DIST.exists():
        return
    web = ROOT / "apps" / "web"
    npm = "npm.cmd" if os.name == "nt" else "npm"
    if not (web / "node_modules").exists():
        subprocess.check_call([npm, "install"], cwd=web)
    subprocess.check_call([npm, "run", "build"], cwd=web)


def main() -> None:
    ensure_venv()
    ensure_web()
    from server.prepare_media import ensure_media

    print("Preparando derivados de imagen…", flush=True)
    ensure_media()
    print("Contrv Ruido en http://127.0.0.1:8000", flush=True)
    os.chdir(ROOT)
    os.execv(
        str(VENV_PYTHON),
        [
            str(VENV_PYTHON),
            "-m",
            "uvicorn",
            "server.app:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8000",
        ],
    )


if __name__ == "__main__":
    main()
