import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { State } from "../components/Cards";
import type { AgendaPayload } from "../types";

export function AgendaPage() {
  const [data, setData] = useState<AgendaPayload | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    api.agenda().then(setData).catch(() => setError(true));
  }, []);

  if (error) return <State label="La agenda no respondió." />;
  if (!data) return <State label="Abriendo la agenda…" />;

  return (
    <section className="sheet">
      <header className="sheet-head">
        <p className="kicker">Fechas</p>
        <h1>{data.title}</h1>
        <p className="dek">{data.empty}</p>
        <nav className="anchor-nav" aria-label="Agenda">
          {data.groups.map((group) => (
            <a key={group.id} href={`#${group.id}`}>
              {group.title}
            </a>
          ))}
        </nav>
      </header>
      {data.groups.map((group) => (
        <section className="hub-block" id={group.id} key={group.id}>
          <h2>{group.title}</h2>
          <p className="empty">{group.dek}</p>
        </section>
      ))}
      <p className="empty">
        Si tienes una fecha para sumar, escríbela en <Link to="/contacto">contacto</Link>.
      </p>
    </section>
  );
}
