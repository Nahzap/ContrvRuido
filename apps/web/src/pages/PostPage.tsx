import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api } from "../api";
import { CardGrid, Photo, State } from "../components/Cards";
import type { PostPayload } from "../types";

export function PostPage() {
  const { slug = "" } = useParams();
  const [data, setData] = useState<PostPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    setData(null);
    setError(false);
    api.post(slug).then(setData).catch(() => setError(true));
  }, [slug]);

  if (error) return <State label="Ese post no está en el archivo." />;
  if (!data) return <State label="Abriendo el post…" />;

  const minutes = Math.max(1, Math.round(data.wordCount / 180));

  return (
    <article className="reading">
      <header className="reading-head">
        <p className="kicker">{data.dateLabel || "Archivo"}</p>
        <h1>{data.title}</h1>
        <p className="dek">{data.summary}</p>
        <p className="meta">
          {minutes} min de lectura
          {data.band ? (
            <>
              {" "}
              · <Link to={`/bandas/${data.band.slug}`}>{data.band.name}</Link>
            </>
          ) : null}
        </p>
      </header>
      {data.heroImage ? (
        <figure className="reading-figure">
          <Photo file={data.heroImage} alt={data.heroAlt} />
        </figure>
      ) : null}
      <div className="prose">
        {data.body.map((paragraph) => (
          <p key={paragraph}>{paragraph}</p>
        ))}
      </div>
      {data.source ? <p className="source">Fuente: {data.source}</p> : null}
      {data.related.length > 0 ? (
        <aside className="related">
          <h2>También en esta sección</h2>
          <CardGrid items={data.related} />
        </aside>
      ) : null}
    </article>
  );
}
