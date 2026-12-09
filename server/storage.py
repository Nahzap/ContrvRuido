"""Archivos que la app escribe al correr.

En esta máquina van a data/. Si el disco es de solo lectura, como en Vercel,
caen a un temporal de esa instancia.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

_writable: bool | None = None


def data_is_writable() -> bool:
    global _writable
    if _writable is None:
        _writable = _probe()
    return _writable


def runtime_file(name: str) -> Path:
    if data_is_writable():
        return DATA / name
    folder = Path(tempfile.gettempdir()) / "contrv-ruido"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / name


def _probe() -> bool:
    try:
        DATA.mkdir(parents=True, exist_ok=True)
        probe = DATA / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return True
    except OSError:
        return False
