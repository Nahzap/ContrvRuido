"""Derivados livianos para la web. Los originales siguen en Promocion Pumapu 2027."""

from __future__ import annotations

import zipfile
from io import BytesIO
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PROMO = ROOT / "Promocion Pumapu 2027"
MEDIA = ROOT / "data" / "media"
READY = MEDIA / ".ready"

ASINCRONO_PHOTOS = PROMO / "bandas" / "Asincrono" / "FOTOS DE BANDA-20261119T203152Z-1-001.zip"
ASINCRONO_LOGOS = PROMO / "bandas" / "Asincrono" / "LOGOS-20261119T203200Z-1-001.zip"
BANDA_201 = PROMO / "bandas" / "201" / "imgenes201_.zip"
SHEUT = PROMO / "bandas" / "sheut"
WOUNDS = PROMO / "bandas" / "Wound of christ"


def _save_photo(image: Image.Image, dest: Path, max_edge: int = 1600) -> None:
    frame = image.convert("RGB")
    frame.thumbnail((max_edge, max_edge), Image.Resampling.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    frame.save(dest, "WEBP", quality=78, method=4)


def _save_logo(image: Image.Image, dest: Path, max_edge: int = 720) -> None:
    frame = image.convert("RGBA")
    frame.thumbnail((max_edge, max_edge), Image.Resampling.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    frame.save(dest, "PNG", optimize=True)


def _open_zip(zip_path: Path, member: str) -> Image.Image:
    with zipfile.ZipFile(zip_path) as archive:
        raw = archive.read(member)
    image = Image.open(BytesIO(raw))
    image.load()
    return image


def _open_file(path: Path) -> Image.Image:
    image = Image.open(path)
    image.load()
    return image


def ensure_media() -> None:
    if READY.exists():
        return
    MEDIA.mkdir(parents=True, exist_ok=True)
    Image.MAX_IMAGE_PIXELS = 150_000_000

    jobs: list[tuple[str, object]] = [
        ("asincrono-01.webp", lambda: _open_zip(ASINCRONO_PHOTOS, "FOTOS DE BANDA/1-0E6A0221.jpg")),
        ("asincrono-02.webp", lambda: _open_zip(ASINCRONO_PHOTOS, "FOTOS DE BANDA/7-0E6A0259_insta_4x5.jpg")),
        ("asincrono-03.webp", lambda: _open_zip(ASINCRONO_PHOTOS, "FOTOS DE BANDA/4-0E6A0231.jpg")),
        ("sheut-01.webp", lambda: _open_file(SHEUT / "DSC06819a.jpg")),
        ("sheut-02.webp", lambda: _open_file(SHEUT / "DSC06804.jpg")),
        ("sheut-03.webp", lambda: _open_file(SHEUT / "DSC06797.jpg")),
        ("sheut-04.webp", lambda: _open_file(SHEUT / "DSC06709.jpg")),
        ("wounds-banda.webp", lambda: _open_file(WOUNDS / "BANDA WOUNDS OF CHRIST.png")),
        ("banda-201.webp", lambda: _open_zip(BANDA_201, "1000004734.jpg")),
    ]
    logos: list[tuple[str, object]] = [
        (
            "asincrono-logo.png",
            lambda: _open_zip(ASINCRONO_LOGOS, "LOGOS/01 ASÍNCRONO LOGO/ASINCRONO LOGO POSITIVO.png"),
        ),
        ("wounds-logo.png", lambda: _open_file(WOUNDS / "LOGO WOUNDS OF CHRIST.png")),
    ]

    for name, opener in jobs:
        dest = MEDIA / name
        if dest.exists():
            continue
        _save_photo(opener(), dest)
    for name, opener in logos:
        dest = MEDIA / name
        if dest.exists():
            continue
        _save_logo(opener(), dest)

    READY.write_text("ok\n", encoding="utf-8")
