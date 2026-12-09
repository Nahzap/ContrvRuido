import { FormEvent, useState } from "react";

type Status = "idle" | "sending" | "saved" | "invalid" | "failed";

export function ContactPage() {
  const [status, setStatus] = useState<Status>("idle");

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const data = new FormData(form);
    const payload = {
      name: String(data.get("name") || "").trim(),
      contact: String(data.get("contact") || "").trim(),
      project: String(data.get("project") || "").trim(),
      message: String(data.get("message") || "").trim(),
    };
    if (payload.name.length < 2 || payload.contact.length < 5 || payload.project.length < 2 || payload.message.length < 10) {
      setStatus("invalid");
      return;
    }
    setStatus("sending");
    try {
      const response = await fetch("/api/messages", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!response.ok) {
        setStatus("failed");
        return;
      }
      form.reset();
      setStatus("saved");
    } catch {
      setStatus("failed");
    }
  }

  return (
    <section className="sheet contact-layout">
      <header className="sheet-head">
        <p className="kicker">Contacto</p>
        <h1>Envíanos tu proyecto.</h1>
        <p className="dek">
          El mensaje se guarda en la base local de este equipo. Desde aquí no sale un correo ni una copia a otro servidor.
        </p>
      </header>
      <form className="form" onSubmit={onSubmit}>
        <label>
          Nombre
          <input name="name" autoComplete="name" required minLength={2} />
        </label>
        <label>
          Contacto
          <input name="contact" autoComplete="email" required minLength={5} placeholder="Correo o teléfono" />
        </label>
        <label>
          Proyecto
          <input name="project" required minLength={2} placeholder="Nombre de la banda" />
        </label>
        <label>
          Mensaje
          <textarea name="message" required minLength={10} rows={6} placeholder="Qué quieres mostrar y desde qué ciudad." />
        </label>
        <button className="button dark" type="submit" disabled={status === "sending"}>
          {status === "sending" ? "Guardando…" : "Guardar en el archivo"}
        </button>
        {status === "saved" ? <p className="form-note">Quedó guardado en este equipo.</p> : null}
        {status === "invalid" ? <p className="form-note">Revisa los campos: el mensaje pide al menos unas líneas.</p> : null}
        {status === "failed" ? <p className="form-note">No se pudo guardar. El servidor local no respondió.</p> : null}
      </form>
    </section>
  );
}
