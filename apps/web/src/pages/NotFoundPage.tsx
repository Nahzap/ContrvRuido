import { Link } from "react-router-dom";

export function NotFoundPage() {
  return (
    <section className="sheet">
      <header className="sheet-head">
        <p className="kicker">404</p>
        <h1>Esa página no está en el archivo.</h1>
        <p className="dek">
          Vuelve al <Link to="/">inicio</Link>.
        </p>
      </header>
    </section>
  );
}
