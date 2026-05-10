# Site Overview — My Costa Rica Casas (Las Reinas Property Management)

Respaldo completo del sitio **https://my-costa-rica-casa.holidayfuture.com/** capturado el 2026-05-10, listo para servir como insumo para el rediseño.

---

## 1. Identidad y contacto

| Campo | Valor |
|---|---|
| Marca pública | **My Costa Rica Casas** |
| Razón social / management | **Las Reinas Property Management** |
| Email de contacto | canadiant@gmail.com |
| Teléfono | +1 (314) 605-6300 |
| Dominio actual | my-costa-rica-casa.holidayfuture.com |
| Plataforma | Hostaway Booking Engine (account ID `141781`) |
| Mercado | Quepos / Manuel Antonio, Costa Rica |
| Stack frontend | Next.js (servido desde `static-production-nextjs.hostaway.eu`) |
| Idiomas declarados | en (default), es, fr, de — sólo en está poblado realmente |
| Tracking | Google Analytics `G-DZF2BQ8W47`, Sentry, Facebook (`fb:app_id 400145353697811`), Osano (cookie consent) |

Ver `assets/logo.jpg`, `assets/og-image.jpg`, `assets/home-hero-bg.jpg`, `assets/about-hero-bg.jpg` para los activos de marca actuales.

---

## 2. Estructura de navegación

Top-nav del sitio actual (5 links + selector de idioma):

1. **Welcome to Our Casas** → `/` — Home con hero + buscador + grid de "top properties" (15 destacadas) + CTA "Explore all properties (17)"
2. **Our Casas** → `/all-listings` — Listado completo con filtros por colección
3. **About Us** → `/about-us` — Hero + tagline ("affordable luxury and attentive hospitality"). Sin copy adicional.
4. **Contact Us** → `/contact-us` — Formulario + datos de contacto
5. **Selector de idioma** — flag en/es/fr/de (sólo en funcional)

Footer:
- Privacy Policy → `/privacy-policy`  ⚠️ texto sin personalizar (dice `141781_2`)
- Terms and conditions → `/terms-and-conditions`  ⚠️ texto sin personalizar (dice `141781_2`)
- Cookie Preferences (modal Osano)

---

## 3. Las 17 propiedades (resumen ejecutivo)

Todas se ubican en la zona **Quepos / Manuel Antonio, Costa Rica**.

Las propiedades se agrupan en 4 colecciones según el listing-type del operador:

### 🟢 Avesolita / Nature Guesthouse (6 unidades — habitaciones individuales y camas dentro de un mismo guesthouse)

| ID | Nombre | Capacidad | Precio base USD/noche | Fotos |
|---|---|---:|---:|---:|
| [502409](properties/502409-private-queen-ac-roomshared-nature-guesthouse/INFO.md) | Private Queen AC Room/Shared Nature Guesthouse | 2 | 43 | 20 |
| [502433](properties/502433-bunk-in-shared-room-wac-forest-viewadult-stay/INFO.md) | Bunk in Shared Room w/AC, Forest View/Adult Stay | 2 | 42 | 25 |
| [512135](properties/512135-queen-loftadult-shared-staytropical-forest-views/INFO.md) | Queen Loft/Adult Shared Stay/Tropical Forest Views | 2 | 36 | 45 |
| [513111](properties/513111-queen-canopy-bedshared-guesthousetropical-views/INFO.md) | Queen Canopy Bed/Shared Guesthouse/Tropical Views | 2 | 36 | 32 |
| [515398](properties/515398-top-bunk-in-nature-guesthouseshared-room-w-ac/INFO.md) | Top Bunk in Nature Guesthouse/Shared Room w AC | 1 | 33 | 25 |
| [519728](properties/519728-avesolitatropical-nature-guesthouse8k-natl-park/INFO.md) | Avesolita/Tropical Nature Guesthouse/8k Nat'l Park (whole house) | 10 | 85 | 91 |

> Las 5 primeras son camas/habitaciones individuales dentro del mismo edificio (Avesolita). La 519728 es el guesthouse completo. Todas comparten la coordenada `9.4385375, -84.1633854`.

### 🟡 Sweet Apartment Suites (3 unidades — Quepos centro, edificio compartido)

| ID | Nombre | Capacidad | Precio base | Rating | Fotos |
|---|---|---:|---:|---:|---:|
| [357244](properties/357244-cool-suitehotspotnear-cafesstoresnatparkbeach/INFO.md) | Cool suite/HotSpot/near cafes/stores/NatPark/Beach | 4 | 45 | 4.90 ★ | 24 |
| [357245](properties/357245-walk-to-townshopsbeachesclose-to-national-park/INFO.md) | Walk to town/shops/beaches/close to National Park | 4 | 59 | 4.90 ★ | 23 |
| [357246](properties/357246-romance-balcony-suitenr-beachnatparkcafesshops/INFO.md) | Romance Balcony Suite/nr Beach/NatPark/Cafes/Shops | 4 | 59 | 4.95 ★ | 16 |

> Todas alrededor de `9.407–9.408, -84.158` — pleno centro de Quepos.

### 🔵 Modern Condos Near Manuel Antonio (4 unidades — pool + condo style)

| ID | Nombre | Capacidad | Precio base | Rating | Fotos |
|---|---|---:|---:|---:|---:|
| [355164](properties/355164-designer-condo-near-storescafesnatpark-beaches/INFO.md) | Designer condo near stores/cafes/NatPark, beaches | 4 | 125 | 4.90 ★ | 27 |
| [356854](properties/356854-2br-courtyard-pool-5k-to-natl-parkfree-parking/INFO.md) | 2BR, Courtyard Pool, 5k to Nat'l Park/Free Parking | 4 | 122 | 4.90 ★ | 34 |
| [400514](properties/400514-2br-pool-oasis-by-cafés-beach-natl-park-tours/INFO.md) | 2BR Pool Oasis by Cafés, Beach, Nat'l Park & Tours | 4 | 128 | 4.95 ★ | 19 |
| [405131](properties/405131-2br-lux-condo-by-beachparkshops-wpool-parking/INFO.md) | 2BR Lux Condo by Beach/Park/Shops w/Pool & Parking | 4 | 81 | 4.95 ★ | 20 |

> Todos ubicados en torno a `9.418–9.419, -84.157` (mismo complejo de condos).

### 🟣 Unique Homes (4 unidades — casas individuales)

| ID | Nombre | Capacidad | Precio base | Rating | Fotos |
|---|---|---:|---:|---:|---:|
| [355075](properties/355075-2br-casitawalk-to-townquick-bus-to-beach-park/INFO.md) | 2BR Casita/Walk to Town/Quick Bus to Beach & Park | 4 | 48 | 4.95 ★ | 22 |
| [355076](properties/355076-private-wildlife-villa-pool-beach-nat-park/INFO.md) | Private Wildlife Villa \| Pool, Beach & Nat Park (Casa de la Reina) | 7 | **362** | 4.95 ★ | 38 |
| [356866](properties/356866-modern-retreat-l-pool-5-mi-to-natl-park-beaches/INFO.md) | Modern Retreat \| Pool, 5 mi to Nat'l Park, Beaches | 4 | 135 | 4.95 ★ | 41 |
| [385043](properties/385043-big-3br2ba-in-quepos-5k-to-natl-park-beaches/INFO.md) | Big 3BR/2BA in Quepos, 5k to Nat'l Park & Beaches | 6 | 119 | 4.95 ★ | 32 |

> 355076 (**Casa de la Reina**) es la propiedad insignia: villa privada con piscina infinity, owners veterinario/zoóloga, hábitat de fauna.
> ⚠️ La coordenada de 385043 (`9.7489, -83.7533`) está mal: cae en otra zona de Costa Rica, no en Quepos. Posiblemente un error de captura en Hostaway que conviene corregir antes del rediseño.

---

## 4. Totales del backup

- **17 propiedades** respaldadas
- **534 fotos** descargadas en resolución original (S3, JPEG)
- **~174 MB** en imágenes de propiedades + **~6 MB** en assets de marca
- **5 páginas** institucionales (home, all-listings, about, contact, privacy, terms)
- HTML crudo de cada listing en `_raw/listing-<id>.html`
- JSON-LD + datos extra de cada propiedad en `properties/<folder>/_metadata.json`
- Resumen estructurado en `_raw/summary.json`

---

## 5. Estructura de carpetas

```
site-backup/
├── SITE-OVERVIEW.md                 ← este archivo
├── assets/
│   ├── logo.jpg                     (logo de la empresa)
│   ├── og-image.jpg                 (imagen para redes sociales)
│   ├── home-hero-bg.jpg             (hero de la home)
│   └── about-hero-bg.jpg            (hero de about-us)
├── pages/
│   ├── about-us.md
│   ├── contact-us.md
│   ├── privacy-policy.md
│   └── terms-and-conditions.md
├── properties/
│   └── <listing-id>-<slug>/
│       ├── INFO.md                  (markdown completo: descripción, amenidades, ubicación + Google Maps, precios, reviews)
│       ├── _metadata.json           (JSON-LD original + extras parseados del HTML)
│       └── photos/
│           ├── 001.jpg
│           ├── 002.jpg
│           └── ...                  (originales S3, ~300-700 KB c/u)
└── _raw/
    ├── listing-<id>.html            (HTML completo de cada listing, por si hay datos no parseados)
    ├── summary.json                 (resumen estructurado de las 17 propiedades)
    └── home.html / all-listings.html (opcionales)
```

---

## 6. Datos clave para el rediseño

### Lo que ya está bien

- ✅ Las **fotos** son de buena calidad y abundantes (16–91 por propiedad).
- ✅ Las **descripciones** están bien escritas, con voz de marca consistente (warm, family-led, eco-conscious, "affordable luxury").
- ✅ Las **amenidades** están exhaustivamente documentadas (Hostaway estandariza esto).
- ✅ Los **ratings** existentes (4.90–4.95 ★) son excelentes y deberían destacarse en el rediseño.
- ✅ Las **coordenadas GPS** están disponibles para casi todas las propiedades → integración con Google Maps trivial.

### Lo que hay que arreglar / mejorar

- ⚠️ **Privacy y Terms** muestran literal "141781_2" como nombre de marca — placeholder que nunca se reemplazó.
- ⚠️ **Coordenada errónea** en 385043 (cae fuera de Quepos).
- ⚠️ **About Us** vacía: sólo hero + tagline. Hay que escribir la historia, equipo, propuesta de valor.
- ⚠️ **Email principal** `canadiant@gmail.com` no luce profesional.
- ⚠️ **Multiidioma declarado** (en/es/fr/de) pero sólo `en` está poblado.
- ⚠️ **Reviews**: el JSON-LD sólo expone 1–2 reviews por propiedad. El widget en vivo del sitio actual tiene más, pero requiere autenticación o JS — habrá que pedir export desde Hostaway si se quieren mover.
- ⚠️ Algunas descripciones son muy largas (la villa Casa de la Reina tiene ~5 KB de texto) — para el rediseño conviene un patrón de "above the fold" + "read more".
- ⚠️ Los **slugs** actuales son numéricos (`/listings/355076`) — para SEO conviene cambiarlos a `/listings/casa-de-la-reina` o similar.
- ⚠️ La **distinción entre "habitaciones individuales" y "guesthouse completo"** dentro de Avesolita confunde — en el listado aparecen 6 entradas con la misma dirección. El rediseño debería resolver esto con una página padre "Avesolita Guesthouse" + sub-listings.

### Oportunidades

- 🎯 **Booking directo**: el sitio está sobre Hostaway, así que el motor de reservas ya existe. El rediseño puede mantener Hostaway como backend (vía API) y construir un frontend custom encima.
- 🎯 **Agrupación visual** clara entre las 4 colecciones (Avesolita, Sweet Suites, Modern Condos, Unique Homes) — hoy aparecen mezcladas en el grid de "top properties".
- 🎯 **Mapa central**: con 17 propiedades en una zona pequeña, un mapa interactivo en la home conecta narrativa + utilidad.
- 🎯 **Casa de la Reina** merece su propia landing premium (es el activo de mayor valor: $362/noche, 4.95★, narrativa única "veterinario/zoólogo + santuario animal").

---

## 7. Coordenadas para mapa unificado

Útiles para construir un mapa custom o KMZ en el rediseño:

| Propiedad | Lat | Lon |
|---|---:|---:|
| 502409 / 502433 / 512135 / 513111 / 515398 / 519728 (Avesolita) | 9.4385375 | -84.1633854 |
| 357244 (Sweet — Cool Suite) | 9.407693 | -84.1580485 |
| 357245 (Sweet — Walk to town) | 9.40791 | -84.15839 |
| 357246 (Sweet — Romance Balcony) | 9.4076771 | -84.1582727 |
| 355164 (Designer Condo) | 9.41891813 | -84.15774814 |
| 356854 (Courtyard Pool) | 9.41866895 | -84.15761487 |
| 400514 (Pool Oasis) | 9.4181313 | -84.1575971 |
| 405131 (Lux Condo) | 9.4189801 | -84.15769854 |
| 355075 (2BR Casita) | 9.44481084 | -84.1585518 |
| 355076 (Casa de la Reina) | 9.4217339 | -84.1573603 |
| 356866 (Modern Retreat) | 9.4427811 | -84.1301194 |
| 385043 (Big 3BR/2BA) | 9.74895137 ⚠️ | -83.75335156 ⚠️ |

---

*Backup generado el 2026-05-10 por scraping del sitio público + S3 de Hostaway. Todas las URLs y coordenadas pertenecen a Las Reinas Property Management. Las imágenes son propiedad del operador.*
