"""API local de Contrv Ruido. Sirve contenido, eventos y la app React ya compilada."""

from __future__ import annotations

import json
import mimetypes
import sqlite3
import unicodedata
import uuid
from datetime import datetime, timezone
from pathlib import Path

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from server import catalog
from server.prepare_media import ensure_media
from server.storage import data_is_writable, runtime_file

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "data" / "content"
MEDIA = ROOT / "data" / "media"
DIST = ROOT / "apps" / "web" / "dist"

SECTION_LABELS = {
    "resena-disco": "Reseña de disco",
    "resena-escena": "Reseña",
    "cobertura": "Cobertura",
    "columna": "Columna",
    "ficha": "Ficha",
    "registro": "Registro fotográfico",
}

EVENT_TYPES = {
    "page_view",
    "scroll_depth",
    "engaged_tick",
    "content_complete",
    "recirculate_click",
    "gallery_open",
    "outbound_click",
}

mimetypes.add_type("image/webp", ".webp")
ensure_media()


def _load(name: str) -> dict | list:
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


def _words(paragraphs: list[str]) -> int:
    return sum(len(part.split()) for part in paragraphs)


def _db() -> sqlite3.Connection:
    path = runtime_file("events.sqlite")
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    return connection


def _init_db() -> None:
    catalog.ensure()
    with _db() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                event_id TEXT PRIMARY KEY,
                occurred_at TEXT NOT NULL,
                session_id TEXT,
                visitor_id TEXT,
                content_id TEXT,
                content_type TEXT,
                section TEXT,
                user_need TEXT,
                event_type TEXT NOT NULL,
                engaged_ms INTEGER,
                scroll_pct INTEGER,
                device_class TEXT,
                referrer_type TEXT
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                name TEXT NOT NULL,
                contact TEXT NOT NULL,
                project TEXT NOT NULL,
                message TEXT NOT NULL
            )
            """
        )


@asynccontextmanager
async def lifespan(_app: FastAPI):
    _init_db()
    yield


app = FastAPI(title="Contrv Ruido", docs_url=None, redoc_url=None, lifespan=lifespan)


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "same-origin"
    return response


def _bands() -> list[dict]:
    return catalog.bands()


def _posts() -> list[dict]:
    return _load("posts.json")


def _galleries() -> list[dict]:
    return catalog.galleries()


def _site() -> dict:
    return _load("site.json")


def _band_map() -> dict[str, dict]:
    return {band["slug"]: band for band in _bands()}


def _public_band(band: dict) -> dict:
    paragraphs = band.get("body") or []
    return {
        "slug": band["slug"],
        "name": band["name"],
        "status": band["status"],
        "city": band.get("city"),
        "genre": band.get("genre"),
        "formed": band.get("formed"),
        "summary": band["summary"],
        "userNeed": band.get("userNeed"),
        "heroImage": band.get("heroImage"),
        "heroAlt": band.get("heroAlt"),
        "logo": band.get("logo"),
        "logoAlt": band.get("logoAlt"),
        "lineup": band.get("lineup") or [],
        "origin": band.get("origin") or paragraphs,
        "style": band.get("style"),
        "discography": band.get("discography"),
        "releases": band.get("releases") or [],
        "photos": band.get("photos") or [],
        "videos": band.get("videos") or [],
        "body": paragraphs,
        "source": band.get("source"),
        "wordCount": _words(paragraphs),
    }


def _public_post(post: dict) -> dict:
    paragraphs = post.get("body") or []
    return {
        "slug": post["slug"],
        "title": post["title"],
        "summary": post["summary"],
        "section": post["section"],
        "userNeed": post.get("userNeed"),
        "dateLabel": post.get("dateLabel"),
        "bandSlug": post.get("bandSlug"),
        "heroImage": post.get("heroImage"),
        "heroAlt": post.get("heroAlt"),
        "body": paragraphs,
        "source": post.get("source"),
        "wordCount": _words(paragraphs),
    }


def _public_gallery(gallery: dict) -> dict:
    return {
        "slug": gallery["slug"],
        "title": gallery["title"],
        "summary": gallery["summary"],
        "placement": gallery["placement"],
        "bandSlug": gallery.get("bandSlug"),
        "userNeed": gallery.get("userNeed"),
        "images": gallery["images"],
        "source": gallery.get("source"),
    }


def _card_from_post(post: dict, kicker: str | None = None) -> dict:
    return {
        "kind": "post",
        "kicker": kicker or SECTION_LABELS.get(post["section"], post["section"]),
        "title": post["title"],
        "dek": post["summary"],
        "href": f"/posts/{post['slug']}",
        "image": post.get("heroImage"),
        "imageAlt": post.get("heroAlt"),
        "dateLabel": post.get("dateLabel"),
    }


def _card_from_band(band: dict) -> dict:
    return {
        "kind": "band",
        "kicker": band.get("genre") or "Banda",
        "title": band["name"],
        "dek": band["summary"],
        "href": f"/bandas/{band['slug']}",
        "image": band.get("heroImage"),
        "imageAlt": band.get("heroAlt"),
        "dateLabel": band.get("formed"),
    }


def _card_from_gallery(gallery: dict) -> dict:
    cover = gallery["images"][0] if gallery["images"] else {}
    return {
        "kind": "gallery",
        "kicker": "Galería",
        "title": gallery["title"],
        "dek": gallery["summary"],
        "href": (
            f"/bandas/{gallery['bandSlug']}#fotos"
            if gallery.get("bandSlug")
            else f"/galerias/{gallery['slug']}"
        ),
        "image": cover.get("file"),
        "imageAlt": cover.get("alt"),
        "dateLabel": None,
    }


@app.get("/api/health")
def health() -> dict:
    return {"ok": True, "service": "contrv-ruido", "storage": "local"}


@app.get("/api/home")
def home() -> dict:
    site = _site()
    images = [gallery["images"][0] for gallery in _galleries() if gallery.get("images")][:3]
    return {
        "name": site["name"],
        "hero": site["hero"],
        "latestTitle": site["latestTitle"],
        "latest": [],
        "directory": site["directory"],
        "bandsTitle": site["bandsTitle"],
        "bands": [_card_from_band(band) for band in _bands()],
        "live": {
            "kicker": site["liveKicker"],
            "title": site["liveTitle"],
            "dek": site["liveDek"],
            "href": "/en-escena#registro",
            "images": images,
        },
        "agenda": site["agenda"],
        "cta": site["cta"],
    }


def _posts_for(section: str) -> list[dict]:
    return [_card_from_post(post) for post in _posts() if post["section"] == section]


def _disc_reviews() -> list[dict]:
    items = []
    for band in _bands():
        if not band.get("releases"):
            continue
        card = _card_from_band(band)
        card["kicker"] = "Reseña de disco"
        card["dek"] = band.get("discography") or band["summary"]
        card["href"] = f"/bandas/{band['slug']}#discografia"
        items.append(card)
    return items


@app.get("/api/medium")
def medium() -> dict:
    return _site()["medium"]


@app.get("/api/hubs/{slug}")
def hub(slug: str) -> dict:
    if slug == "en-escena":
        return {
            "slug": slug,
            "kicker": "En escena",
            "title": "En escena.",
            "dek": "Cobertura de una fecha, reseña del show y registro fotográfico. Las fotos enlazan a la banda.",
            "blocks": [
                {
                    "id": "cobertura",
                    "title": "Cobertura de eventos",
                    "dek": "Sin coberturas cargadas. El archivo no trae crónicas de fechas.",
                    "items": _posts_for("cobertura"),
                },
                {
                    "id": "resena",
                    "title": "Reseña",
                    "dek": "Sin reseñas de shows. Las reseñas de discos están en Entre líneas.",
                    "items": _posts_for("resena-escena"),
                },
                {
                    "id": "registro",
                    "title": "Registro fotográfico",
                    "dek": "Fotografías de prensa. Cada serie abre la ficha de su banda.",
                    "items": [_card_from_gallery(gallery) for gallery in _galleries()],
                },
            ],
        }
    if slug == "entre-lineas":
        return {
            "slug": slug,
            "kicker": "Entre líneas",
            "title": "Entre líneas.",
            "dek": "Reseñas de discos en el orden del resumen: origen, sonido e influencias, discografía.",
            "blocks": [
                {
                    "id": "discos",
                    "title": "Reseñas de discos",
                    "dek": "Wounds of Christ, Asíncrono, Diametral, Grimtotem y Sheut, en ese orden.",
                    "items": _disc_reviews(),
                },
                {
                    "id": "columnas",
                    "title": "Columnas",
                    "dek": "Sin columnas cargadas.",
                    "items": _posts_for("columna"),
                },
            ],
        }
    raise HTTPException(status_code=404, detail="Sección no encontrada")


@app.get("/api/sections/{slug}")
def section(slug: str) -> dict:
    site = _site()
    found = next((item for item in site.get("sections", []) if item["slug"] == slug), None)
    if found is None:
        raise HTTPException(status_code=404, detail="Sección no encontrada")
    kind = found["kind"]
    if kind == "posts":
        items = [
            _card_from_post(post, found["kicker"])
            for post in _posts()
            if post["section"] == found["section"]
        ]
    elif kind == "bands":
        items = [_card_from_band(band) for band in _bands()]
    elif kind == "galleries":
        items = [
            _card_from_gallery(gallery)
            for gallery in _galleries()
            if gallery["placement"] == found["placement"]
        ]
    else:
        items = []
    return {**found, "items": items}


@app.get("/api/posts")
def posts() -> list[dict]:
    return [_public_post(post) for post in _posts()]


@app.get("/api/posts/{slug}")
def post_detail(slug: str) -> dict:
    found = next((post for post in _posts() if post["slug"] == slug), None)
    if found is None:
        raise HTTPException(status_code=404, detail="Post no encontrado")
    payload = _public_post(found)
    band = _band_map().get(found.get("bandSlug"))
    payload["band"] = {"slug": band["slug"], "name": band["name"]} if band else None
    payload["related"] = [
        _card_from_post(post)
        for post in _posts()
        if post["slug"] != slug and post["section"] == found["section"]
    ][:3]
    return payload


@app.get("/api/bands")
def bands() -> list[dict]:
    return [_public_band(band) for band in _bands()]


@app.get("/api/bands/{slug}")
def band_detail(slug: str) -> dict:
    found = next((band for band in _bands() if band["slug"] == slug), None)
    if found is None:
        raise HTTPException(status_code=404, detail="Banda no encontrada")
    payload = _public_band(found)
    owned = [gallery for gallery in _galleries() if gallery.get("bandSlug") == slug]
    payload["galleries"] = [_public_gallery(gallery) for gallery in owned]
    payload["photos"] = [
        {**image, "gallery": gallery["slug"]}
        for gallery in owned
        for image in gallery["images"]
    ]
    payload["posts"] = [
        _public_post(post) for post in _posts() if post.get("bandSlug") == slug
    ]
    payload["related"] = [
        _card_from_band(band) for band in _bands() if band["slug"] != slug and band["status"] == "publicado"
    ][:3]
    return payload


@app.get("/api/galleries/{slug}")
def gallery_detail(slug: str) -> dict:
    found = next((gallery for gallery in _galleries() if gallery["slug"] == slug), None)
    if found is None:
        raise HTTPException(status_code=404, detail="Galería no encontrada")
    payload = _public_gallery(found)
    band = _band_map().get(found.get("bandSlug"))
    payload["band"] = {"slug": band["slug"], "name": band["name"]} if band else None
    payload["related"] = [
        _card_from_gallery(gallery) for gallery in _galleries() if gallery["slug"] != slug
    ][:3]
    return payload


def _fold(text: str) -> str:
    normalized = unicodedata.normalize("NFD", text.casefold())
    return "".join(char for char in normalized if unicodedata.category(char) != "Mn")


@app.get("/api/search")
def search(q: str = "") -> dict:
    query = _fold(q.strip())
    if len(query) < 2:
        return {"q": q, "items": []}
    items = []
    for post in _posts():
        haystack = _fold(" ".join([post["title"], post["summary"], *post.get("body", [])]))
        if query in haystack:
            items.append(_card_from_post(post))
    for band in _bands():
        members = " ".join(person["name"] + " " + person["role"] for person in band.get("lineup") or [])
        releases = " ".join(
            f"{item['title']} {item.get('note') or ''}" for item in band.get("releases") or []
        )
        haystack = _fold(
            " ".join(
                [
                    band["name"],
                    band["summary"],
                    band.get("genre") or "",
                    band.get("style") or "",
                    band.get("discography") or "",
                    releases,
                    members,
                    *(band.get("origin") or []),
                    *(band.get("body") or []),
                ]
            )
        )
        if query in haystack:
            items.append(_card_from_band(band))
    return {"q": q, "items": items}


@app.get("/api/agenda")
def agenda() -> dict:
    site = _site()
    return site["agenda"]


class EventIn(BaseModel):
    sessionId: str = Field(min_length=8, max_length=80)
    visitorId: str = Field(min_length=8, max_length=80)
    contentId: str | None = Field(default=None, max_length=160)
    contentType: str | None = Field(default=None, max_length=40)
    section: str | None = Field(default=None, max_length=40)
    userNeed: str | None = Field(default=None, max_length=40)
    eventType: str
    engagedMs: int | None = Field(default=None, ge=0, le=3_600_000)
    scrollPct: int | None = Field(default=None, ge=0, le=100)
    deviceClass: str | None = Field(default=None, max_length=20)
    referrerType: str | None = Field(default=None, max_length=20)


@app.post("/api/events", status_code=201)
def create_event(event: EventIn) -> dict:
    if event.eventType not in EVENT_TYPES:
        raise HTTPException(status_code=422, detail="Tipo de evento no admitido")
    event_id = str(uuid.uuid4())
    occurred_at = datetime.now(timezone.utc).isoformat()
    with _db() as connection:
        connection.execute(
            """
            INSERT INTO events (
                event_id, occurred_at, session_id, visitor_id, content_id, content_type,
                section, user_need, event_type, engaged_ms, scroll_pct, device_class, referrer_type
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                event_id,
                occurred_at,
                event.sessionId,
                event.visitorId,
                event.contentId,
                event.contentType,
                event.section,
                event.userNeed,
                event.eventType,
                event.engagedMs,
                event.scrollPct,
                event.deviceClass,
                event.referrerType,
            ),
        )
    return {"eventId": event_id, "occurredAt": occurred_at}


@app.get("/api/kpis")
def kpis() -> dict:
    with _db() as connection:
        totals = connection.execute(
            """
            SELECT
                COUNT(*) AS events,
                SUM(CASE WHEN event_type = 'page_view' THEN 1 ELSE 0 END) AS page_views,
                COUNT(DISTINCT visitor_id) AS visitors,
                COUNT(DISTINCT session_id) AS sessions
            FROM events
            """
        ).fetchone()
        by_type = connection.execute(
            "SELECT event_type, COUNT(*) AS total FROM events GROUP BY event_type ORDER BY total DESC"
        ).fetchall()
    return {
        "events": totals["events"],
        "pageViews": totals["page_views"] or 0,
        "visitors": totals["visitors"],
        "sessions": totals["sessions"],
        "byType": [{"eventType": row["event_type"], "total": row["total"]} for row in by_type],
    }


class MessageIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    contact: str = Field(min_length=5, max_length=120)
    project: str = Field(min_length=2, max_length=120)
    message: str = Field(min_length=10, max_length=2000)


@app.post("/api/messages", status_code=201)
def create_message(payload: MessageIn) -> dict:
    message_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    with _db() as connection:
        connection.execute(
            """
            INSERT INTO messages (id, created_at, name, contact, project, message)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (message_id, created_at, payload.name.strip(), payload.contact.strip(), payload.project.strip(), payload.message.strip()),
        )
    on_this_machine = data_is_writable()
    return {
        "id": message_id,
        "stored": "local" if on_this_machine else "temporal",
        "note": (
            "El mensaje quedó en la base local de este equipo."
            if on_this_machine
            else "El mensaje se guardó solo en esta instancia y no persiste en el despliegue."
        ),
    }


app.mount("/media", StaticFiles(directory=str(MEDIA)), name="media")


def _register_frontend() -> None:
    if hasattr(app, "frontend") and (DIST / "index.html").is_file():
        app.frontend("/", directory="apps/web/dist", fallback="index.html")
        return

    @app.get("/")
    def index() -> FileResponse:
        return _spa_file("index.html")

    @app.get("/{full_path:path}")
    def spa(full_path: str) -> FileResponse:
        return _spa_file(full_path)


_register_frontend()


def _spa_file(full_path: str) -> FileResponse:
    index = DIST / "index.html"
    if not index.exists():
        raise HTTPException(status_code=503, detail="Falta la compilación de apps/web. Ejecuta servir.py.")
    if full_path:
        candidate = (DIST / full_path).resolve()
        dist_root = DIST.resolve()
        if str(candidate).startswith(str(dist_root)) and candidate.is_file():
            return FileResponse(candidate)
    return FileResponse(index)
