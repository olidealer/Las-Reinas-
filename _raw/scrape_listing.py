#!/usr/bin/env python3
"""
Scrapes a single property listing from my-costa-rica-casa.holidayfuture.com
- Downloads the HTML
- Extracts JSON-LD structured data
- Downloads all photos (original S3 high-resolution)
- Generates INFO.md per property
"""
import json
import os
import re
import sys
import urllib.request
import urllib.error
from pathlib import Path

BACKUP_ROOT = Path("/sessions/sharp-cool-bardeen/mnt/las reinas/site-backup")
PROPERTIES_DIR = BACKUP_ROOT / "properties"
RAW_DIR = BACKUP_ROOT / "_raw"
SITE_BASE = "https://my-costa-rica-casa.holidayfuture.com"

UA = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/605.1.15 "
                  "(KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

def fetch(url, binary=False, retries=3):
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
                if binary:
                    return data
                return data.decode("utf-8", errors="replace")
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as e:
            if attempt == retries - 1:
                raise
            print(f"  ! Retry {attempt+1} for {url}: {e}", file=sys.stderr)


def slugify(name, max_len=60):
    s = re.sub(r"[^\w\s-]", "", name.lower())
    s = re.sub(r"[-\s]+", "-", s).strip("-")
    return s[:max_len]


def extract_jsonld(html):
    m = re.search(
        r'<script type="application/ld\+json">(.*?)</script>',
        html,
        re.DOTALL,
    )
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError:
        return None


def extract_extra_info(html):
    """Extracts data not in JSON-LD: bedrooms, bathrooms, beds, host name, etc."""
    info = {}
    # Title elements
    m = re.search(r'<title>([^<]+)</title>', html)
    if m:
        info["page_title"] = m.group(1).strip()
    # Look in __next_f embedded data
    # bedrooms, bathrooms - usually visible as plain text, e.g. "3 bedrooms"
    for key, label in [
        ("bedrooms", "bedrooms?"),
        ("bathrooms", "bathrooms?"),
        ("beds", "beds?"),
        ("guests", "guests?"),
    ]:
        m = re.search(rf'\\"{key}\\":(\d+)', html)
        if m:
            info[key] = int(m.group(1))
    # Listing type / property type
    m = re.search(r'\\"propertyTypeId\\":(\d+)', html)
    if m:
        info["propertyTypeId"] = int(m.group(1))
    m = re.search(r'\\"roomType\\":\\"([^\\"]+)\\"', html)
    if m:
        info["roomType"] = m.group(1)
    # bookingType / Currency
    m = re.search(r'\\"currencyCode\\":\\"([^\\"]+)\\"', html)
    if m:
        info["currency"] = m.group(1)
    # Min nights
    m = re.search(r'\\"minNights\\":(\d+)', html)
    if m:
        info["minNights"] = int(m.group(1))
    m = re.search(r'\\"maxNights\\":(\d+)', html)
    if m:
        info["maxNights"] = int(m.group(1))
    # Cleaning fee
    m = re.search(r'\\"cleaningFee\\":([\d.]+)', html)
    if m:
        info["cleaningFee"] = float(m.group(1))
    # Check-in/out times
    m = re.search(r'\\"checkInTimeStart\\":(\d+)', html)
    if m:
        info["checkInTimeStart"] = int(m.group(1))
    m = re.search(r'\\"checkOutTime\\":(\d+)', html)
    if m:
        info["checkOutTime"] = int(m.group(1))
    # Cancellation policy
    m = re.search(r'\\"cancellationPolicy\\":\\"([^\\"]+)\\"', html)
    if m:
        info["cancellationPolicy"] = m.group(1)
    # Listing rating (from review block)
    m = re.search(r'\\"listingTypeName\\":\\"([^\\"]+)\\"', html)
    if m:
        info["listingTypeName"] = m.group(1).replace("\\u0026", "&")
    # Public address (street if exposed)
    m = re.search(r'\\"publicAddress\\":\\"([^\\"]+)\\"', html)
    if m:
        info["publicAddress"] = m.group(1)
    return info


def download_image(url, dest_path):
    """Downloads image from S3 (high-res original)."""
    try:
        data = fetch(url, binary=True)
        dest_path.write_bytes(data)
        return len(data)
    except Exception as e:
        print(f"  ! Failed to download {url}: {e}", file=sys.stderr)
        return 0


def write_info_md(prop_dir, listing_id, jsonld, extra, photo_files):
    name = jsonld["name"]
    desc = jsonld.get("description", "")
    addr = jsonld.get("address", {})
    geo = jsonld.get("geo", {})
    contains = jsonld.get("containsPlace", {})
    occupancy = contains.get("occupancy")
    amenities = [a["name"] for a in contains.get("amenityFeature", [])]
    rating = jsonld.get("aggregateRating", {})
    reviews = jsonld.get("review", [])
    offers = jsonld.get("offers", {})

    lat = geo.get("latitude")
    lon = geo.get("longitude")
    gmaps = f"https://www.google.com/maps?q={lat},{lon}" if lat and lon else "n/a"
    gmaps_search = (
        f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"
        if lat and lon else "n/a"
    )

    md = []
    md.append(f"# {name}")
    md.append("")
    md.append(f"**Listing ID:** `{listing_id}`  ")
    md.append(f"**URL original:** {jsonld.get('url', SITE_BASE + '/listings/' + str(listing_id))}  ")
    if extra.get("listingTypeName"):
        md.append(f"**Colección:** {extra['listingTypeName']}  ")
    md.append("")

    # Quick stats
    md.append("## Datos rápidos")
    md.append("")
    if occupancy:
        md.append(f"- Capacidad: **{occupancy} huéspedes**")
    if extra.get("bedrooms") is not None:
        md.append(f"- Habitaciones: **{extra['bedrooms']}**")
    if extra.get("beds") is not None:
        md.append(f"- Camas: **{extra['beds']}**")
    if extra.get("bathrooms") is not None:
        md.append(f"- Baños: **{extra['bathrooms']}**")
    if offers.get("price"):
        md.append(f"- Precio base: **{offers['price']} {offers.get('priceCurrency','USD')}/noche**")
    if rating:
        md.append(
            f"- Rating: **{rating.get('ratingValue','-')}/{rating.get('bestRating',5)}** "
            f"({rating.get('reviewCount',0)} reviews)"
        )
    if extra.get("minNights") is not None:
        md.append(f"- Noches mínimas: {extra['minNights']}")
    if extra.get("maxNights") is not None and extra["maxNights"] < 9999:
        md.append(f"- Noches máximas: {extra['maxNights']}")
    if extra.get("cleaningFee"):
        md.append(f"- Cleaning fee: {extra['cleaningFee']} {extra.get('currency','USD')}")
    if extra.get("checkInTimeStart") is not None:
        md.append(f"- Check-in: {extra['checkInTimeStart']:02d}:00 — Check-out: {extra.get('checkOutTime', '?'):02d}:00")
    if extra.get("cancellationPolicy"):
        md.append(f"- Política de cancelación: `{extra['cancellationPolicy']}`")
    md.append("")

    # Location
    md.append("## Ubicación")
    md.append("")
    locality = addr.get("addressLocality", "")
    country = addr.get("addressCountry", "")
    if locality or country:
        md.append(f"- Ciudad: **{locality}**")
        md.append(f"- País: **{country}**")
    if extra.get("publicAddress"):
        md.append(f"- Dirección pública: {extra['publicAddress']}")
    if lat and lon:
        md.append(f"- Coordenadas: `{lat}, {lon}`")
        md.append(f"- [Abrir en Google Maps]({gmaps})")
        md.append(f"- [Buscar en Google Maps]({gmaps_search})")
    md.append("")

    # Description
    md.append("## Descripción")
    md.append("")
    md.append(desc.strip())
    md.append("")

    # Amenities
    if amenities:
        md.append("## Amenidades")
        md.append("")
        for a in amenities:
            md.append(f"- {a}")
        md.append("")

    # Reviews summary
    if reviews:
        md.append("## Reviews destacadas")
        md.append("")
        for r in reviews:
            author = r.get("author", {}).get("name", "Anon")
            rv = r.get("ratingValue", "-")
            dt = r.get("datePublished", "")
            md.append(f"- ⭐ {rv}/5 — {author} ({dt})")
        md.append("")

    # Photos index
    md.append("## Fotos")
    md.append("")
    md.append(f"Total: **{len(photo_files)}** imágenes (originales S3)")
    md.append("")
    md.append(f"Carpeta local: `./photos/`")
    md.append("")
    for f in photo_files:
        md.append(f"- ![{f}](photos/{f})")
    md.append("")

    # Footer
    md.append("---")
    md.append("")
    md.append(f"*Respaldo generado automáticamente desde {SITE_BASE}/listings/{listing_id}*")

    (prop_dir / "INFO.md").write_text("\n".join(md), encoding="utf-8")


def process_listing(listing_id):
    print(f"\n=== Listing {listing_id} ===")
    url = f"{SITE_BASE}/listings/{listing_id}"
    html = fetch(url)
    if not html:
        print(f"  ! Empty response for {url}")
        return None

    # Save raw HTML for record
    (RAW_DIR / f"listing-{listing_id}.html").write_text(html, encoding="utf-8")

    jsonld = extract_jsonld(html)
    if not jsonld:
        print(f"  ! No JSON-LD found for {listing_id}")
        return None

    extra = extract_extra_info(html)
    name = jsonld.get("name", f"listing-{listing_id}")
    slug = slugify(name)
    folder_name = f"{listing_id}-{slug}"
    prop_dir = PROPERTIES_DIR / folder_name
    photos_dir = prop_dir / "photos"
    photos_dir.mkdir(parents=True, exist_ok=True)

    # Save raw JSON-LD + extras
    (prop_dir / "_metadata.json").write_text(
        json.dumps({"jsonld": jsonld, "extra": extra}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    # Download images
    images = jsonld.get("image", [])
    photo_files = []
    print(f"  > {len(images)} images to download")
    for i, img_url in enumerate(images, 1):
        ext = ".jpg"
        fname = f"{i:03d}{ext}"
        dest = photos_dir / fname
        if dest.exists() and dest.stat().st_size > 1000:
            photo_files.append(fname)
            continue
        size = download_image(img_url, dest)
        if size > 0:
            photo_files.append(fname)
            print(f"    [{i}/{len(images)}] {fname} ({size//1024} KB)")
        else:
            print(f"    [{i}/{len(images)}] FAILED")

    # Write INFO.md
    write_info_md(prop_dir, listing_id, jsonld, extra, photo_files)
    print(f"  > Wrote INFO.md, {len(photo_files)} photos saved")
    return {"id": listing_id, "name": name, "slug": slug, "folder": folder_name,
            "photos": len(photo_files), "occupancy": jsonld.get("containsPlace", {}).get("occupancy"),
            "bedrooms": extra.get("bedrooms"), "bathrooms": extra.get("bathrooms"),
            "price": jsonld.get("offers", {}).get("price"),
            "rating": jsonld.get("aggregateRating", {}).get("ratingValue"),
            "reviewCount": jsonld.get("aggregateRating", {}).get("reviewCount"),
            "lat": jsonld.get("geo", {}).get("latitude"),
            "lon": jsonld.get("geo", {}).get("longitude"),
            "city": jsonld.get("address", {}).get("addressLocality"),
            "country": jsonld.get("address", {}).get("addressCountry"),
            "collection": extra.get("listingTypeName")}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: scrape_listing.py <id1> [id2] ...")
        sys.exit(1)
    results = []
    for lid in sys.argv[1:]:
        try:
            r = process_listing(lid)
            if r:
                results.append(r)
        except Exception as e:
            print(f"  !! Error processing {lid}: {e}", file=sys.stderr)
    # Append summary to a results.json
    summary_path = BACKUP_ROOT / "_raw" / "summary.json"
    existing = []
    if summary_path.exists():
        existing = json.loads(summary_path.read_text())
    existing_ids = {r["id"] for r in existing}
    for r in results:
        if r["id"] not in existing_ids:
            existing.append(r)
        else:
            for i, e in enumerate(existing):
                if e["id"] == r["id"]:
                    existing[i] = r
    summary_path.write_text(json.dumps(existing, indent=2, ensure_ascii=False))
    print(f"\nDone. Summary at {summary_path}")
