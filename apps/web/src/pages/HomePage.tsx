import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { CardGrid, Photo, State } from "../components/Cards";
import type { HomePayload } from "../types";

export function HomePage() {
  const [data, setData] = useState<HomePayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    api.home().then(setData).catch(() => setError(true));
  }, []);

  if (error) return <State label="El archivo local no respondió." />;
  if (!data) return <State label="Abriendo el archivo…" />;

  return (
    <>
      <section className="hero">
        <div className="hero-copy">
          <p className="kicker">{data.hero.kicker}</p>
          <h1>{data.hero.title}</h1>
          <p className="dek">{data.hero.dek}</p>
          <Link className="text-link" to={data.hero.href}>
            {data.hero.linkLabel} <span aria-hidden="true">→</span>
          </Link>
        </div>
        <div className="hero-media">
          <Photo file={data.hero.image} alt={data.hero.imageAlt} />
        </div>
      </section>

      <section className="block">
        <div className="directory">
          {data.directory.map((item) => (
            <Link key={item.href} to={item.href}>
              <h2>{item.title}</h2>
              <p>{item.dek}</p>
            </Link>
          ))}
        </div>
      </section>

      <section className="block" id="bandas">
        <div className="block-head">
          <h2>{data.bandsTitle}</h2>
        </div>
        <CardGrid items={data.bands} />
        <p className="agenda-line">
          <span>Agenda.</span> {data.agenda.dek} <Link to="/agenda">Ver agenda</Link>
        </p>
      </section>

      <section className="live">
        <div>
          <p className="kicker">{data.live.kicker}</p>
          <h2>{data.live.title}</h2>
          <p>{data.live.dek}</p>
          <Link className="text-link" to={data.live.href}>
            Ver galería <span aria-hidden="true">→</span>
          </Link>
        </div>
        <div className="live-grid">
          {data.live.images.map((image) => (
            <Photo key={image.file} file={image.file} alt={image.alt} />
          ))}
        </div>
      </section>

      <section className="cta">
        <h2>{data.cta.title}</h2>
        <p>{data.cta.dek}</p>
        <Link className="button" to={data.cta.href}>
          {data.cta.label} <span aria-hidden="true">→</span>
        </Link>
      </section>
    </>
  );
}
