# Contrv Ruido

Prototipo del sitio. El contenido público está en `data/content` y el catálogo de bandas en `server/catalog.py`.

## Correr en local

```bash
python servir.py
```

Abre http://127.0.0.1:8000. La primera vez crea el entorno, instala dependencias y compila la web.

La carpeta `Promocion Pumapu 2027` guarda los originales y no se sube al repositorio. Las imágenes ya listas para la web están en `data/media`.

## Vercel

El repositorio se importa tal cual. Vercel usa Python 3.12. Cada push a `main` puede volver a publicar el sitio.

En Vercel el disco no conserva cambios: los mensajes del formulario y las métricas de visita viven solo en la instancia que los recibió. El contenido del prototipo sí queda publicado.
