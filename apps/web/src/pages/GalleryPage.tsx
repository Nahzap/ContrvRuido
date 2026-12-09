import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api, sendEvent } from "../api";
import { CardGrid, State } from "../components/Cards";
import type { GalleryPayload } from "../types";

export function GalleryPage() {
  const { slug = "" } = useParams();
  const [data, setData] = useState<GalleryPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    setData(null);
    setError(false);
    api
      .gallery(slug)
      .then((payload) => {
        setData(payload);
        sendEvent({
          eventType: "gallery_open",
          contentId: payload.slug,
          contentType: "gallery",
          referrerType: "internal",
        });
      })
      .catch(() => setError(true));
  }, [slug]);

  if (error) return <State label="Esa galería no está en el archivo." />;
  if (!data) return <State label="Abriendo la galería…" />;

  return (
    <article className="sheet">
      <header className="sheet-head">
        <p className="kicker">Galería</p>
        <h1>{data.title}</h1>
        <p className="dek">{data.summary}</p>
        {data.band ? (
          <p className="meta">
            <Link to={`/bandas/${data.band.slug}`}>{data.band.name}</Link>
          </p>
        ) : null}
      </header>
      <div className="gallery-grid">
        {data.images.map((image) => (
          <figure key={image.file}>
            <img src={`/media/${image.file}`} alt={image.alt} />
            <figcaption>{image.credit}</figcaption>
          </figure>
        ))}
      </div>
      {data.source ? <p className="source">Fuente: {data.source}</p> : null}
      {data.related.length > 0 ? (
        <aside className="related">
          <h2>Más registro</h2>
          <CardGrid items={data.related} />
        </aside>
      ) : null}
    </article>
  );
}
