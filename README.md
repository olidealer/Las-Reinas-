# Las Reinas — My Costa Rica Casas (Site Backup)

Respaldo completo del sitio público **https://my-costa-rica-casa.holidayfuture.com/** (Las Reinas Property Management) capturado el 2026-05-10. Insumo para el rediseño del sitio.

## Contenido

- **[SITE-OVERVIEW.md](SITE-OVERVIEW.md)** — Resumen ejecutivo: estructura del sitio, marca, navegación, las 17 propiedades agrupadas por colección, hallazgos para el rediseño.
- **[properties/](properties/)** — Una carpeta por cada una de las 17 propiedades. Cada carpeta contiene:
  - `INFO.md` — descripción completa, amenidades, ubicación con Google Maps, precios, reviews.
  - `_metadata.json` — JSON-LD original + datos extraídos del HTML.
  - `photos/` — fotos originales en alta resolución (S3, JPEG).
- **[pages/](pages/)** — About Us, Contact Us, Privacy Policy, Terms (con notas de rediseño).
- **[assets/](assets/)** — Logo, og-image, hero backgrounds.
- **[_raw/](_raw/)** — HTML crudo de cada listing + `summary.json` + el script `scrape_listing.py` para volver a generar todo.

## Totales

- 17 propiedades
- 534 fotografías originales
- 4 páginas institucionales
- ~187 MB

## Estructura

```
.
├── SITE-OVERVIEW.md
├── README.md
├── assets/
├── pages/
├── properties/
│   └── <listing-id>-<slug>/
│       ├── INFO.md
│       ├── _metadata.json
│       └── photos/
└── _raw/
    ├── listing-<id>.html
    ├── summary.json
    └── scrape_listing.py
```
