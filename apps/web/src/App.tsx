import { Navigate, Route, Routes } from "react-router-dom";
import { Shell } from "./layout/Shell";
import { AgendaPage } from "./pages/AgendaPage";
import { BandPage } from "./pages/BandPage";
import { ContactPage } from "./pages/ContactPage";
import { GalleryPage } from "./pages/GalleryPage";
import { HomePage } from "./pages/HomePage";
import { HubPage } from "./pages/HubPage";
import { MediumPage } from "./pages/MediumPage";
import { NotFoundPage } from "./pages/NotFoundPage";
import { PostPage } from "./pages/PostPage";
import { SearchPage } from "./pages/SearchPage";

export function App() {
  return (
    <Routes>
      <Route element={<Shell />}>
        <Route index element={<HomePage />} />
        <Route path="contraruido" element={<MediumPage />} />
        <Route path="en-escena" element={<HubPage slug="en-escena" />} />
        <Route path="entre-lineas" element={<HubPage slug="entre-lineas" />} />
        <Route path="en-vivo" element={<Navigate to="/en-escena" replace />} />
        <Route path="fuera-de-cuadro" element={<Navigate to="/en-escena#registro" replace />} />
        <Route path="en-rotacion" element={<Navigate to="/entre-lineas#discos" replace />} />
        <Route path="bajo-el-radar" element={<Navigate to="/#bandas" replace />} />
        <Route path="agenda" element={<AgendaPage />} />
        <Route path="contacto" element={<ContactPage />} />
        <Route path="buscar" element={<SearchPage />} />
        <Route path="posts/:slug" element={<PostPage />} />
        <Route path="bandas/:slug" element={<BandPage />} />
        <Route path="galerias/:slug" element={<GalleryPage />} />
        <Route path="*" element={<NotFoundPage />} />
      </Route>
    </Routes>
  );
}
