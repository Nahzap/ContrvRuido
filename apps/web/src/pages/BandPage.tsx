import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { api } from "../api";
import { CardGrid, Photo, State } from "../components/Cards";
import type { BandPayload } from "../types";

export function BandPage() {
  const { slug = "" } = useParams();
  const [data, setData] = useState<BandPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    setData(null);
    setError(false);
    api.band(slug).then(setData).catch(() => setError(true));
  }, [slug]);

  if (error) return <State label="Esa banda no está en el archivo." />;
  if (!data) return <State label="Abriendo la ficha…" />;

  const facts = [data.city, data.genre, data.formed ? `Desde ${data.formed}` : null].filter(Boolean);

  return (
    <article className="reading">
      <header className="band-hero">
        <div>
          <p className="kicker">{data.status === "preparacion" ? "En preparación" : "Ficha"}</p>
          <h1>{data.name}</h1>
          <p className="dek">{data.summary}</p>
          {facts.length > 0 ? <p className="meta">{facts.join(" · ")}</p> : null}
        </div>
        <Photo file={data.heroImage} alt={data.heroAlt || data.name} />
      </header>
      <nav className="anchor-nav band-anchors" aria-label={`Contenido de ${data.name}`}>
        <a href="#origen">Origen de la banda</a>
        <a href="#sonido">Sonido - influencias</a>
        <a href="#discografia">Discografía</a>
        <a href="#integrantes">Integrantes</a>
        <a href="#fotos">Fotos</a>
        <a href="#videos">Videos</a>
      </nav>
      {data.logo ? (
        <img className="band-logo" src={`/media/${data.logo}`} alt={data.logoAlt || `Logotipo de ${data.name}`} />
      ) : null}
      <section className="prose" id="origen">
        <h2>Origen de la banda</h2>
        {data.origin.length === 0 ? <p>{data.summary}</p> : data.origin.map((paragraph) => <p key={paragraph}>{paragraph}</p>)}
      </section>
      <section className="prose" id="sonido">
        <h2>Sonido - influencias</h2>
        <p>{data.style || "El resumen no consigna el sonido."}</p>
      </section>
      <section className="mention" id="discografia">
        <h2>Discografía</h2>
        <p>{data.discography || "El resumen no consigna discografía."}</p>
        {data.releases.length > 0 ? (
          <table className="discog">
            <thead>
              <tr>
                <th>Año</th>
                <th>Trabajo</th>
                <th>Formato</th>
              </tr>
            </thead>
            <tbody>
              {data.releases.map((release) => (
                <tr key={`${release.year}-${release.title}`}>
                  <td>{release.year}</td>
                  <td>
                    {release.title}
                    {release.note ? <span>{release.note}</span> : null}
                  </td>
                  <td>{release.kind}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : null}
      </section>
      <section className="lineup" id="integrantes">
        <h2>Integrantes</h2>
        {data.lineup.length === 0 ? (
          <p>El resumen no nombra la alineación.</p>
        ) : (
          <ul>
            {data.lineup.map((person) => (
              <li key={person.name}>
                <strong>{person.name}</strong>
                <span>{person.role}</span>
              </li>
            ))}
          </ul>
        )}
      </section>
      <section className="mention" id="fotos">
        <h2>Fotos</h2>
        {data.photos.length === 0 ? (
          <p>Esta carpeta no trae fotografías sueltas.</p>
        ) : (
          <div className="gallery-grid">
            {data.photos.map((image) => (
              <figure key={image.file}>
                <img src={`/media/${image.file}`} alt={image.alt} />
                <figcaption>{image.credit}</figcaption>
              </figure>
            ))}
          </div>
        )}
      </section>
      <section className="mention" id="videos">
        <h2>Videos</h2>
        {data.videos.length === 0 ? (
          <p>Esta carpeta no trae videos ni enlaces.</p>
        ) : (
          <ul>
            {data.videos.map((video) => (
              <li key={video.url}>
                <a href={video.url}>{video.title}</a>
              </li>
            ))}
          </ul>
        )}
      </section>
      {data.source ? <p className="source">Fuente: {data.source}</p> : null}
      <aside className="related">
        <h2>Otras fichas</h2>
        <CardGrid items={data.related} />
      </aside>
    </article>
  );
}
