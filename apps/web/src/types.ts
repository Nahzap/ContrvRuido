export type Card = {
  kind: string;
  kicker: string;
  title: string;
  dek: string;
  href: string;
  image: string | null;
  imageAlt: string | null;
  dateLabel: string | null;
};

export type ImageFile = {
  file: string;
  alt: string;
  credit: string;
};

export type HomePayload = {
  name: string;
  hero: {
    kicker: string;
    title: string;
    dek: string;
    href: string;
    linkLabel: string;
    image: string;
    imageAlt: string;
  };
  latestTitle: string;
  latest: Card[];
  live: {
    kicker: string;
    title: string;
    dek: string;
    href: string;
    images: ImageFile[];
  };
  directory: { title: string; dek: string; href: string }[];
  bandsTitle: string;
  bands: Card[];
  agenda: AgendaPayload;
  cta: {
    title: string;
    dek: string;
    href: string;
    label: string;
  };
};

export type SectionPayload = {
  slug: string;
  title: string;
  kicker: string;
  dek: string;
  items: Card[];
};

export type PostPayload = {
  slug: string;
  title: string;
  summary: string;
  section: string;
  userNeed: string | null;
  dateLabel: string | null;
  heroImage: string | null;
  heroAlt: string | null;
  body: string[];
  source: string | null;
  wordCount: number;
  band: { slug: string; name: string } | null;
  related: Card[];
};

export type Lineup = { name: string; role: string };

export type BandPayload = {
  slug: string;
  name: string;
  status: string;
  city: string | null;
  genre: string | null;
  formed: string | null;
  summary: string;
  heroImage: string | null;
  heroAlt: string | null;
  logo: string | null;
  logoAlt: string | null;
  lineup: Lineup[];
  origin: string[];
  style: string | null;
  discography: string | null;
  releases: { year: string; title: string; kind: string; note: string | null }[];
  photos: ImageFile[];
  videos: { title: string; url: string }[];
  body: string[];
  source: string | null;
  wordCount: number;
  galleries: GalleryShot[];
  posts: { slug: string; title: string; dateLabel: string | null }[];
  related: Card[];
};

export type GalleryShot = {
  slug: string;
  title: string;
  summary: string;
  images: ImageFile[];
  source: string | null;
};

export type GalleryPayload = GalleryShot & {
  band: { slug: string; name: string } | null;
  related: Card[];
};

export type AgendaPayload = {
  title: string;
  dek: string;
  empty: string;
  groups: { id: string; title: string; dek: string }[];
};

export type HubPayload = {
  slug: string;
  kicker: string;
  title: string;
  dek: string;
  blocks: { id: string; title: string; dek: string; items: Card[] }[];
};

export type MediumPayload = {
  title: string;
  dek: string;
  parts: { id: string; title: string; body: string[] }[];
};
