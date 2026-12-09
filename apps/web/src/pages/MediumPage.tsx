import { useEffect, useState } from "react";
import { api } from "../api";
import { State } from "../components/Cards";
import type { MediumPayload } from "../types";

export function MediumPage() {
  const [data, setData] = useState<MediumPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    api.medium().then(setData).catch(() => setError(true));
  }, []);

  if (error) return <State label="La página del medio no respondió." />;
  if (!data) return <State label="Abriendo Contraruido…" />;

  return (
    <article className="sheet">
      <header className="sheet-head">
        <p className="kicker">El medio</p>
        <h1>{data.title}</h1>
        <p className="dek">{data.dek}</p>
        <nav className="anchor-nav" aria-label="Contraruido">
          {data.parts.map((part) => (
            <a key={part.id} href={`#${part.id}`}>
              {part.title}
            </a>
          ))}
        </nav>
      </header>
      {data.parts.map((part) => (
        <section className="hub-block" id={part.id} key={part.id}>
          <h2>{part.title}</h2>
          {part.body.map((paragraph) => (
            <p key={paragraph}>{paragraph}</p>
          ))}
        </section>
      ))}
    </article>
  );
}
