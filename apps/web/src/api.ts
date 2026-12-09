async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(path);
  if (!response.ok) {
    throw new Error(`No se pudo cargar ${path}`);
  }
  return response.json() as Promise<T>;
}

export const api = {
  home: () => getJson<import("./types").HomePayload>("/api/home"),
  section: (slug: string) => getJson<import("./types").SectionPayload>(`/api/sections/${slug}`),
  post: (slug: string) => getJson<import("./types").PostPayload>(`/api/posts/${slug}`),
  band: (slug: string) => getJson<import("./types").BandPayload>(`/api/bands/${slug}`),
  gallery: (slug: string) => getJson<import("./types").GalleryPayload>(`/api/galleries/${slug}`),
  search: (q: string) => getJson<{ q: string; items: import("./types").Card[] }>(`/api/search?q=${encodeURIComponent(q)}`),
  agenda: () => getJson<import("./types").AgendaPayload>("/api/agenda"),
  medium: () => getJson<import("./types").MediumPayload>("/api/medium"),
  hub: (slug: string) => getJson<import("./types").HubPayload>(`/api/hubs/${slug}`),
};

const VISITOR_KEY = "contrv.visitor";
const SESSION_KEY = "contrv.session";

function storageId(storage: Storage, key: string): string {
  const current = storage.getItem(key);
  if (current) return current;
  const created = crypto.randomUUID();
  storage.setItem(key, created);
  return created;
}

export function sendEvent(partial: {
  eventType: string;
  contentId?: string;
  contentType?: string;
  section?: string;
  userNeed?: string;
  referrerType?: string;
}): void {
  const visitorId = storageId(localStorage, VISITOR_KEY);
  const sessionId = storageId(sessionStorage, SESSION_KEY);
  const deviceClass = window.matchMedia("(max-width: 800px)").matches ? "mobile" : "desktop";
  const body = {
    visitorId,
    sessionId,
    deviceClass,
    referrerType: partial.referrerType ?? (document.referrer ? "internal" : "direct"),
    ...partial,
  };
  void fetch("/api/events", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
    keepalive: true,
  }).catch(() => undefined);
}
