"""Catálogo local. El orden es el de Reseñas post.docx: origen, sonido, discografía."""

from __future__ import annotations

import sqlite3

from server.storage import runtime_file

SOURCE = "Promocion Pumapu 2027 / docs/Reseñas post.docx"
VERSION = "1"

# Orden del documento, no el de la portada.
BANDS: list[dict] = [
    {
        "slug": "wounds-of-christ",
        "name": "Wounds of Christ",
        "city": "Hualpén",
        "formed": "2005",
        "genre": "Brutal death metal",
        "status": "publicado",
        "summary": "Brutal death metal de Hualpén, formado en 2005 por Hugo Ojeda.",
        "origin": "Formada en 2005 en Hualpén, Región del Biobío, de la mano de su vocalista Hugo Ojeda, esta banda de brutal death metal sostiene el legado del metal extremo a través de un sonido contundente y líricas cargadas de temáticas apocalípticas, sobrenaturales y antirreligiosas.",
        "style": "Influencias arraigadas en Dying Fetus, Suffocation, Disgorge y Deeds of Flesh.",
        "discography": "Debutaron en 2007 con su primer demo, Despising the Christian Race. En 2022 presentaron Flaxum Taxillatum, su trabajo más destacado y reciente hasta la fecha del resumen.",
        "hero": ("wounds-banda.webp", "Fotografía de Wounds of Christ"),
        "logo": ("wounds-logo.png", "Logotipo de Wounds of Christ"),
        "members": [
            ("Hugo Ojeda", "Voz"),
            ("Fabián Muñoz", "Integrante"),
            ("Hugo Oyarzúa", "Integrante"),
            ("Álvaro Poveda", "Integrante"),
            ("Pablo Bravo", "Integrante"),
        ],
        "releases": [
            ("2007", "Despising the Christian Race", "Demo", "Primer demo."),
            ("2022", "Flaxum Taxillatum", "Disco", "Trabajo más destacado y reciente hasta la fecha del resumen."),
        ],
        "photos": [
            ("wounds-banda.webp", "Fotografía de Wounds of Christ"),
        ],
    },
    {
        "slug": "asincrono",
        "name": "Asíncrono",
        "city": "Santiago",
        "formed": "2020",
        "genre": "Metal documental",
        "status": "publicado",
        "summary": "Metal documental formado en 2020 en Santiago por Daniel Ortiz.",
        "origin": "Formada en 2020 en Santiago de Chile (Región Metropolitana) por Daniel Ortiz. La propuesta convierte hechos históricos y conflictos sociales en experiencias sonoras y sensoriales, para preservar la memoria, cuestionar la realidad y abrir espacios de reflexión.",
        "style": "Fusiona metal moderno, progresivo, djent y elementos experimentales, con indagación histórica en cada etapa creativa.",
        "discography": "El álbum debut es Fractum Terra. El camino empezó en septiembre de 2025 con Caravana de la Muerte, siguió en diciembre con Viento Blanco, en enero de 2026 con Genocidio Selk'nam y en agosto con Normalidad, cuarto adelanto previo a la publicación definitiva.",
        "hero": ("asincrono-01.webp", "Fotografía de prensa de Asíncrono"),
        "logo": ("asincrono-logo.png", "Logotipo de Asíncrono"),
        "members": [
            ("Paula Loza", "Voz"),
            ("Rodrigo Zepeda", "Voz"),
            ("Daniel Ortiz", "Guitarra"),
            ("Guillermo Pereira", "Batería"),
            ("Benjamín Ulloa", "Bajo"),
        ],
        "releases": [
            ("2025", "Caravana de la Muerte", "Single", "Septiembre de 2025. Primer single."),
            ("2025", "Viento Blanco", "Single", "Diciembre de 2025. Inspirado en la tragedia de Antuco."),
            ("2026", "Genocidio Selk'nam", "Single", "Enero de 2026."),
            ("2026", "Normalidad", "Single", "Agosto de 2026. Cuarto adelanto."),
            ("2026", "Fractum Terra", "Álbum", "Debut. El resumen no fija el día de la publicación definitiva."),
        ],
        "photos": [
            ("asincrono-01.webp", "Fotografía de prensa de Asíncrono"),
            ("asincrono-02.webp", "Fotografía de prensa de Asíncrono, formato vertical"),
            ("asincrono-03.webp", "Fotografía de prensa de Asíncrono, tercera toma"),
        ],
    },
    {
        "slug": "diametral",
        "name": "Diametral",
        "city": None,
        "formed": "2012",
        "genre": "Death melódico, thrash, groove y metalcore",
        "status": "publicado",
        "summary": "Banda chilena de metal extremo, activa desde 2012.",
        "origin": "Activa desde 2012. El resumen le atribuye más de una década y la ubica entre las agrupaciones más sólidas de la escena nueva del metal nacional. Han compartido cartel con In Flames, Asking Alexandria, The Devil Wears Prada, Nervosa, Krisiun y Carnifex, y figuran en The Metal Fest 2025 y en el Wacken Metal Battle. La reseña no nombra ciudad ni alineación.",
        "style": "Precisión, modernidad y agresividad en vivo. Fusiona death metal melódico, thrash, groove y metalcore. Los comienzos fueron técnicos y progresivos; desde 2018 evolucionó hacia una propuesta más melódica, contemporánea y directa, con influencias de Killswitch Engage, In Flames y Trivium.",
        "discography": "Debut discográfico en 2015 con Mente Opuesta, de la etapa técnica y progresiva. En 2018 publicaron Hell in Me y Screams in Silence.",
        "hero": None,
        "logo": None,
        "members": [],
        "releases": [
            ("2015", "Mente Opuesta", "Disco", "Debut. Etapa técnica y progresiva."),
            ("2018", "Hell in Me", "Disco", "Giro melódico y moderno."),
            ("2018", "Screams in Silence", "Disco", "Junto con Hell in Me, llevó la música fuera del país."),
        ],
        "photos": [],
    },
    {
        "slug": "grimtotem",
        "name": "Grimtotem",
        "city": "Concepción",
        "formed": "2011",
        "genre": "Pagan folk metal",
        "status": "publicado",
        "summary": "Pagan folk metal de Concepción, Arauco y Coronel, formada en 2011.",
        "origin": "Nacida en 2011 en Concepción, con músicos de Arauco, Coronel y la capital penquista. El debut oficial fue en 2014, con Sadism, Undercroft y Execrator. En octubre de 2015 tocaron en el Pagan Fest Chile III junto a Turisas. En marzo de 2019 se presentaron en el Femme Metale, en Perú, con Strogena, Vulture y Mandrágora. En vivo han usado trutrucas.",
        "style": "La catalogan como pagan metal. La arquitectura fusiona death metal melódico, black, pagan y folk, con guitarras y teclados. Las letras trabajan la memoria de los territorios, leyendas, cultura autóctona y pasajes en mapudungún.",
        "discography": "Demo Wengan (2014), EP Invunche (2016), singles Espíritu del bosque (2021) y El golfo y el humedal resisten (2022). En 2026 anticipan un álbum con Leftraru y Batalla de Lagunillas.",
        "hero": None,
        "logo": None,
        "members": [
            ("Carolina Rebolledo", "Voz y guitarra"),
            ("Cristian Ruiz", "Guitarra y coros"),
            ("Rodrigo Castillo", "Bajo y coros"),
            ("Maximiliano Sobarzo", "Batería"),
            ("Nicolás Molina", "Teclados"),
        ],
        "releases": [
            ("2014", "Wengan", "Demo", None),
            ("2016", "Invunche", "EP", "Primer EP de estudio."),
            ("2021", "Espíritu del bosque", "Single", None),
            ("2022", "El golfo y el humedal resisten", "Single", None),
            ("2026", "Leftraru", "Single", "Adelanto del álbum de estudio."),
            ("2026", "Batalla de Lagunillas", "Single", "Adelanto del álbum de estudio."),
        ],
        "photos": [],
    },
    {
        "slug": "sheut",
        "name": "Sheut",
        "city": "Concepción",
        "formed": "2023",
        "genre": "Djent, metalcore y metal progresivo",
        "status": "publicado",
        "summary": "Banda de Concepción nacida en 2023 a partir de Bad Connections.",
        "origin": "Nacida en 2023 en Concepción por impulso de Juan Pineda, desde su proyecto anterior, Bad Connections. Sumó primero a Lucas Landeros (guitarra) y David Calderón (bajo), y después a César Cerda (guitarra) y Camilo Alegría (batería). Con Regardless recorrieron Teatro Lihuen, Casa de la Música, Bandera 1001, Caja Acústica y Estudio Mirador. Fueron semifinalistas de ConceSuena y del Wacken Metal Battle. El resumen no asigna el instrumento de Juan Pineda.",
        "style": "Tecnicismo y riffs firmes, con voces limpias y rasgadas según la tensión del pasaje. Regardless trae djent, metalcore y metal progresivo. Anathema abre hacia el shoegaze, cercano a Loathe, y pasajes de thall. Las letras de ese material trabajan la ansiedad, el pánico y el desahogo.",
        "discography": "EP Regardless (2025). En septiembre de 2026 publicaron el single Anathema, adelanto del primer álbum, en desarrollo y previsto para el segundo semestre de 2027.",
        "hero": ("sheut-02.webp", "Sheut de cuerpo entero, fotografía de prensa"),
        "logo": None,
        "members": [
            ("Juan Pineda", "Fundador"),
            ("Lucas Landeros", "Guitarra"),
            ("César Cerda", "Guitarra"),
            ("David Calderón", "Bajo"),
            ("Camilo Alegría", "Batería"),
        ],
        "releases": [
            ("2025", "Regardless", "EP", "Carta de presentación."),
            ("2026", "Anathema", "Single", "Septiembre de 2026. Adelanto del primer álbum."),
            ("2027", "Primer álbum", "Álbum", "En desarrollo. Previsto para el segundo semestre de 2027."),
        ],
        "photos": [
            ("sheut-02.webp", "Sheut de cuerpo entero, fotografía de prensa"),
            ("sheut-03.webp", "Retrato de grupo de Sheut"),
            ("sheut-04.webp", "Sheut frente a un arbusto en flor"),
            ("sheut-01.webp", "Sheut desde arriba, con desenfoque de movimiento"),
        ],
    },
    {
        "slug": "krohma",
        "name": "Krohma",
        "city": "Concepción",
        "formed": "2015",
        "genre": "Metal progresivo y alternativo",
        "status": "publicado",
        "summary": "Metal progresivo y alternativo de Concepción, formado en 2015. La carpeta de fotos está vacía.",
        "origin": "Formada en 2015 en Concepción. Estuvo en hiatus desde 2019 hasta el año anterior al resumen, y volvió con el sonido ya consolidado. En vivo pintan los rostros de negro. La carpeta del disco se llama Khroma; el texto dice Krohma. No hay fotografías en esa carpeta.",
        "style": "Atmósferas densas y complejas, con profundidad emocional. Referentes del resumen: Gojira, Tool y Russian Circles. Pasajes técnicos, riffs contundentes y cambios de dinámica.",
        "discography": "El resumen no consigna discografía.",
        "hero": None,
        "logo": None,
        "members": [
            ("Nicolás Loyola", "Guitarra y voces"),
            ("Pablo Llanos", "Bajo y voces"),
            ("Felipe Llanos", "Guitarra"),
            ("Kevin Careaga", "Batería"),
        ],
        "releases": [],
        "photos": [],
    },
    {
        "slug": "201",
        "name": "201",
        "city": "Concepción",
        "formed": "2024",
        "genre": "Groove metal",
        "status": "publicado",
        "summary": "Groove metal formado en 2024 en Concepción, a partir de un concurso de talentos juveniles.",
        "origin": "Nacida en 2024, cuando sus integrantes se conocieron en un concurso de talentos juveniles. El resumen la ubica entre las propuestas nuevas de Concepción. Primer lugar en el concurso de Bandas Escolares de Patio 366, y selección para el debut en Concepción de Austral, junto a Chimalguen, en el Teatro Lihuen.",
        "style": "Groove metal. Influencias marcadas por Sepultura, Children of Bodom, Pantera y Slipknot. Las letras trabajan la crítica social y los cuestionamientos existenciales.",
        "discography": "El resumen no consigna discografía.",
        "hero": ("banda-201.webp", "Fotografía de 201"),
        "logo": None,
        "members": [
            ("Logan Vlad", "Voz"),
            ("Gabriel Briones", "Guitarra"),
            ("Andrés Contreras", "Guitarra"),
            ("Vicente Pincheira", "Batería"),
            ("Cristóbal Lépez", "Bajo"),
        ],
        "releases": [],
        "photos": [
            ("banda-201.webp", "Fotografía de 201"),
        ],
    },
    {
        "slug": "before-breathing",
        "name": "Before Breathing",
        "city": None,
        "formed": None,
        "genre": None,
        "status": "preparacion",
        "summary": "Figura en el resumen, sin texto de origen, sonido ni discografía, y la carpeta no trae fotos.",
        "origin": "",
        "style": "",
        "discography": "",
        "hero": None,
        "logo": None,
        "members": [],
        "releases": [],
        "photos": [],
    },
    {
        "slug": "devil-presley",
        "name": "Devil Presley",
        "city": None,
        "formed": None,
        "genre": None,
        "status": "preparacion",
        "summary": "Figura en el resumen, sin texto de origen, sonido ni discografía, y la carpeta no trae fotos.",
        "origin": "",
        "style": "",
        "discography": "",
        "hero": None,
        "logo": None,
        "members": [],
        "releases": [],
        "photos": [],
    },
]


def _db_path():
    return runtime_file("catalog.sqlite")


def _connect() -> sqlite3.Connection:
    path = _db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def ensure() -> None:
    path = _db_path()
    if path.exists():
        with _connect() as connection:
            try:
                row = connection.execute("SELECT value FROM meta WHERE key = 'version'").fetchone()
            except sqlite3.OperationalError:
                row = None
        if row is not None and row["value"] == VERSION:
            return
        path.unlink()
    _seed()


def _seed() -> None:
    with _connect() as connection:
        connection.executescript(
            """
            CREATE TABLE meta (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            CREATE TABLE bands (
                slug TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT,
                formed TEXT,
                genre TEXT,
                status TEXT NOT NULL,
                summary TEXT NOT NULL,
                origin TEXT NOT NULL,
                style TEXT NOT NULL,
                discography TEXT NOT NULL,
                hero_file TEXT,
                hero_alt TEXT,
                logo_file TEXT,
                logo_alt TEXT,
                source TEXT NOT NULL,
                sort_order INTEGER NOT NULL UNIQUE
            );
            CREATE TABLE members (
                id INTEGER PRIMARY KEY,
                band_slug TEXT NOT NULL REFERENCES bands(slug) ON DELETE CASCADE,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                sort_order INTEGER NOT NULL
            );
            CREATE TABLE releases (
                id INTEGER PRIMARY KEY,
                band_slug TEXT NOT NULL REFERENCES bands(slug) ON DELETE CASCADE,
                year TEXT NOT NULL,
                title TEXT NOT NULL,
                kind TEXT NOT NULL,
                note TEXT,
                sort_order INTEGER NOT NULL
            );
            CREATE TABLE media (
                id INTEGER PRIMARY KEY,
                band_slug TEXT NOT NULL REFERENCES bands(slug) ON DELETE CASCADE,
                kind TEXT NOT NULL,
                file TEXT NOT NULL,
                alt TEXT NOT NULL,
                credit TEXT NOT NULL,
                sort_order INTEGER NOT NULL
            );
            """
        )
        connection.execute("INSERT INTO meta (key, value) VALUES ('version', ?)", (VERSION,))
        for index, band in enumerate(BANDS, start=1):
            hero = band["hero"]
            logo = band["logo"]
            connection.execute(
                """
                INSERT INTO bands (
                    slug, name, city, formed, genre, status, summary, origin, style, discography,
                    hero_file, hero_alt, logo_file, logo_alt, source, sort_order
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    band["slug"],
                    band["name"],
                    band["city"],
                    band["formed"],
                    band["genre"],
                    band["status"],
                    band["summary"],
                    band["origin"],
                    band["style"],
                    band["discography"],
                    hero[0] if hero else None,
                    hero[1] if hero else None,
                    logo[0] if logo else None,
                    logo[1] if logo else None,
                    SOURCE,
                    index,
                ),
            )
            for order, (name, role) in enumerate(band["members"], start=1):
                connection.execute(
                    "INSERT INTO members (band_slug, name, role, sort_order) VALUES (?, ?, ?, ?)",
                    (band["slug"], name, role, order),
                )
            for order, (year, title, kind, note) in enumerate(band["releases"], start=1):
                connection.execute(
                    """
                    INSERT INTO releases (band_slug, year, title, kind, note, sort_order)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (band["slug"], year, title, kind, note, order),
                )
            for order, (file_name, alt) in enumerate(band["photos"], start=1):
                connection.execute(
                    """
                    INSERT INTO media (band_slug, kind, file, alt, credit, sort_order)
                    VALUES (?, 'photo', ?, ?, ?, ?)
                    """,
                    (band["slug"], file_name, alt, "Archivo Promoción Pumapu 2027", order),
                )
            if logo:
                connection.execute(
                    """
                    INSERT INTO media (band_slug, kind, file, alt, credit, sort_order)
                    VALUES (?, 'logo', ?, ?, ?, 0)
                    """,
                    (band["slug"], logo[0], logo[1], "Archivo Promoción Pumapu 2027"),
                )


def _paragraphs(text: str) -> list[str]:
    return [part.strip() for part in text.split("\n") if part.strip()]


def bands() -> list[dict]:
    ensure()
    with _connect() as connection:
        rows = connection.execute("SELECT * FROM bands ORDER BY sort_order").fetchall()
        result = []
        for row in rows:
            slug = row["slug"]
            members = connection.execute(
                "SELECT name, role FROM members WHERE band_slug = ? ORDER BY sort_order",
                (slug,),
            ).fetchall()
            releases = connection.execute(
                "SELECT year, title, kind, note FROM releases WHERE band_slug = ? ORDER BY sort_order",
                (slug,),
            ).fetchall()
            photos = connection.execute(
                "SELECT file, alt, credit FROM media WHERE band_slug = ? AND kind = 'photo' ORDER BY sort_order",
                (slug,),
            ).fetchall()
            result.append(
                {
                    "slug": slug,
                    "name": row["name"],
                    "status": row["status"],
                    "city": row["city"],
                    "genre": row["genre"],
                    "formed": row["formed"],
                    "summary": row["summary"],
                    "origin": _paragraphs(row["origin"]),
                    "style": row["style"] or None,
                    "discography": row["discography"] or None,
                    "releases": [dict(item) for item in releases],
                    "heroImage": row["hero_file"],
                    "heroAlt": row["hero_alt"],
                    "logo": row["logo_file"],
                    "logoAlt": row["logo_alt"],
                    "lineup": [dict(item) for item in members],
                    "photos": [dict(item) for item in photos],
                    "videos": [],
                    "body": _paragraphs(row["origin"]),
                    "source": row["source"],
                    "sortOrder": row["sort_order"],
                }
            )
        return result


def galleries() -> list[dict]:
    items = []
    for band in bands():
        if not band["photos"]:
            continue
        items.append(
            {
                "slug": band["slug"],
                "title": band["name"],
                "summary": "Registro fotográfico de la carpeta de la banda.",
                "placement": "registro",
                "bandSlug": band["slug"],
                "userNeed": "inspire",
                "images": band["photos"],
                "source": band["source"],
            }
        )
    return items
