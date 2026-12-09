import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { api } from "../api";
import { CardGrid, State } from "../components/Cards";
import type { Card } from "../types";

export function SearchPage() {
  const [params] = useSearchParams();
  const q = params.get("q") || "";
  const [items, setItems] = useState<Card[] | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    setItems(null);
    setError(false);
    api
      .search(q)
      .then((payload) => setItems(payload.items))
      .catch(() => setError(true));
  }, [q]);

  if (error) return <State label="La búsqueda no respondió." />;

  return (
    <section className="sheet">
      <header className="sheet-head">
        <p className="kicker">Búsqueda</p>
        <h1>{q ? `Resultados para “${q}”` : "Busca en el archivo"}</h1>
        <p className="dek">Localiza bandas, integrantes, reseñas y fotos dentro de los registros.</p>
      </header>
      {items === null ? (
        <State label="Buscando…" />
      ) : (
        <CardGrid items={items} empty={q ? `Nada en el archivo coincide con “${q}”.` : "Escribe al menos dos letras."} />
      )}
    </section>
  );
}
