import { useEffect, useState } from "react";
import { api } from "../api";
import { CardGrid, State } from "../components/Cards";
import type { SectionPayload } from "../types";

export function SectionPage({ slug }: { slug: string }) {
  const [data, setData] = useState<SectionPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    setData(null);
    setError(false);
    api.section(slug).then(setData).catch(() => setError(true));
  }, [slug]);

  if (error) return <State label="Esta sección no está en el archivo." />;
  if (!data) return <State label="Abriendo la sección…" />;

  return (
    <section className="sheet">
      <header className="sheet-head">
        <p className="kicker">{data.kicker}</p>
        <h1>{data.title}</h1>
        <p className="dek">{data.dek}</p>
      </header>
      <CardGrid items={data.items} />
    </section>
  );
}
