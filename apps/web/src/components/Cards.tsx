import { Link } from "react-router-dom";
import { sendEvent } from "../api";
import type { Card } from "../types";

function mark(title: string): string {
  const clean = title.replace(/[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9 ]/g, "").trim();
  const parts = clean.split(/\s+/).filter(Boolean);
  if (parts.length === 0) return "CR";
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase();
  return (parts[0][0] + parts[1][0]).toUpperCase();
}

export function Photo({
  file,
  alt,
  className = "",
}: {
  file: string | null;
  alt: string | null;
  className?: string;
}) {
  if (!file) {
    return <div className={`fallback ${className}`.trim()}>{mark(alt || "CR")}</div>;
  }
  return <img src={`/media/${file}`} alt={alt ?? ""} className={className} />;
}

export function CardGrid({
  items,
  empty = "Esta sección todavía no tiene piezas en el archivo.",
}: {
  items: Card[];
  empty?: string;
}) {
  if (items.length === 0) {
    return <p className="empty">{empty}</p>;
  }
  return (
    <div className="card-grid">
      {items.map((item) => (
        <article className="card" key={item.href}>
          <Link
            to={item.href}
            onClick={() =>
              sendEvent({
                eventType: "recirculate_click",
                contentId: item.href,
                contentType: item.kind,
                referrerType: "internal",
              })
            }
          >
            <div className="card-media">
              <Photo file={item.image} alt={item.imageAlt || item.title} />
            </div>
            <p className="kicker">{item.kicker}</p>
            <h2>{item.title}</h2>
            <p>{item.dek}</p>
            <span className="more">Entrar</span>
          </Link>
        </article>
      ))}
    </div>
  );
}

export function State({ label }: { label: string }) {
  return <p className="empty">{label}</p>;
}
