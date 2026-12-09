import { FormEvent, useEffect, useRef, useState } from "react";
import { NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { sendEvent } from "../api";

const NAV = [
  { to: "/contraruido", label: "Contraruido", end: false },
  { to: "/", label: "Inicio", end: true },
  { to: "/en-escena", label: "En escena", end: false },
  { to: "/entre-lineas", label: "Entre líneas", end: false },
  { to: "/agenda", label: "Agenda", end: false },
  { to: "/contacto", label: "Contacto", end: false },
  { to: "/buscar", label: "Buscar", end: false },
];

function contentType(pathname: string): string {
  if (pathname.startsWith("/posts/")) return "post";
  if (pathname.startsWith("/bandas/")) return "band";
  if (pathname.startsWith("/galerias/")) return "gallery";
  return "page";
}

export function Shell() {
  const location = useLocation();
  const navigate = useNavigate();
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const firstView = useRef(true);

  useEffect(() => {
    setOpen(false);
    const referrerType = firstView.current ? (document.referrer ? "external" : "direct") : "internal";
    firstView.current = false;
    sendEvent({
      eventType: "page_view",
      contentId: location.pathname,
      contentType: contentType(location.pathname),
      referrerType,
    });
  }, [location.pathname]);

  function onSearch(event: FormEvent) {
    event.preventDefault();
    const next = query.trim();
    if (next.length < 2) return;
    navigate(`/buscar?q=${encodeURIComponent(next)}`);
    setOpen(false);
  }

  return (
    <>
      <a className="skip" href="#contenido">
        Saltar al contenido
      </a>
      <header className="topbar">
        <NavLink className="brand" to="/" end>
          CONTRV <span>RUIDO</span>
        </NavLink>
        <button
          className="nav-toggle"
          type="button"
          aria-expanded={open}
          aria-controls="menu-principal"
          onClick={() => setOpen((value) => !value)}
        >
          Menú
        </button>
        <nav id="menu-principal" className={open ? "nav open" : "nav"} aria-label="Secciones">
          {NAV.map((item) => (
            <NavLink key={item.to} to={item.to} end={item.end}>
              {item.label}
            </NavLink>
          ))}
        </nav>
        <form className="search" role="search" onSubmit={onSearch}>
          <label className="sr" htmlFor="q">
            Buscar en el archivo
          </label>
          <input
            id="q"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="Buscar"
            autoComplete="off"
          />
        </form>
      </header>
      <main id="contenido">
        <Outlet />
      </main>
      <footer className="colophon">
        <strong>CONTRV RUIDO</strong>
        <span>Archivo local · Promoción Pumapu 2027</span>
      </footer>
    </>
  );
}
