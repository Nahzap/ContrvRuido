import { useEffect, useState } from "react";
import { api } from "../api";
import { CardGrid, State } from "../components/Cards";
import type { HubPayload } from "../types";

export function HubPage({ slug }: { slug: string }) {
  const [data, setData] = useState<HubPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    setData(null);
    setError(false);
    api.hub(slug).then(setData).catch(() => setError(true));
  }, [slug]);

  if (error) return <State label="Esta sección no está en el archivo." />;
  if (!data) return <State label="Abriendo la sección…" />;

  return (
    <article className="sheet">
      <header className="sheet-head">
        <p className="kicker">{data.kicker}</p>
        <h1>{data.title}</h1>
        <p className="dek">{data.dek}</p>
        <nav className="anchor-nav" aria-label={data.title}>
          {data.blocks.map((block) => (
            <a key={block.id} href={`#${block.id}`}>
              {block.title}
            </a>
          ))}
        </nav>
      </header>
      {data.blocks.map((block) => (
        <section className="hub-block" id={block.id} key={block.id}>
          <h2>{block.title}</h2>
          <p className="dek">{block.dek}</p>
          {block.items.length > 0 ? <CardGrid items={block.items} /> : null}
        </section>
      ))}
    </article>
  );
}
