#!/usr/bin/env python3
"""
Generate an iiRDS 1.3 JSON-LD graph sidecar from the 96-entry Master Research Log.
Reads static/research-log/index.html (8 inline) + entries-archive.html (88 archived)
and writes static/research-log/iirds.jsonld + root mirror research-log/iirds.jsonld.
"""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC_INDEX = ROOT / "static" / "research-log" / "index.html"
STATIC_ARCHIVE = ROOT / "static" / "research-log" / "entries-archive.html"
OUT_STATIC = ROOT / "static" / "research-log" / "iirds.jsonld"
OUT_MIRROR = ROOT / "research-log" / "iirds.jsonld"

PACKAGE_URN = "urn:sha256:c0d4dca026ba5ed971d41b99914d2c81fa358c6581aae6501b18229b490cb6d0"
BASE_URL = "https://alanpruitt.com/research-log/"


def strip_tags(raw: str) -> str:
    text = re.sub(r"<[^>]+>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def parse_articles(html_text: str) -> list[dict]:
    articles = re.findall(
        r'<article\b([^>]*)class="log-card"([^>]*)>(.*?)</article>',
        html_text,
        flags=re.S,
    )
    items = []
    for a_pre, a_post, body in articles:
        attrs = f"{a_pre} {a_post}"
        slug_m = re.search(r'id="([^"]+)"', attrs)
        tags_m = re.search(r'data-tags="([^"]*)"', attrs)
        idx_m = re.search(r'ENTRY\s+(\d+)\s*/\s*(\d+)', body)
        title_m = re.search(r'<h3 class="entry-title"[^>]*>(.*?)</h3>', body, flags=re.S)

        slug = slug_m.group(1) if slug_m else ""
        tags = tags_m.group(1).split() if tags_m and tags_m.group(1).strip() else []
        idx = int(idx_m.group(1)) if idx_m else 0
        title = strip_tags(title_m.group(1)) if title_m else slug

        # Extract human date prefix if present (e.g., "December 28, 2026")
        date_m = re.match(r"([A-Z][a-z]+ \d{1,2}, \d{4})", title)
        date_label = date_m.group(1) if date_m else "2026"

        # Detect standards/mandates mentioned in entry body for graph linking
        plain_body = strip_tags(body)
        refs = []
        for pattern, ref_url in [
            (r"ISO 14289-1|PDF/UA-1|veraPDF", "https://alanpruitt.com/accessibility/#pdfua-ledger"),
            (r"iiRDS 1\.3", "https://www.iirds.org/materials/version-13"),
            (r"WCAG 2\.2|9:1", "https://www.w3.org/TR/WCAG22/"),
            (r"OpenACR", "https://alanpruitt.com/accessibility/"),
            (r"RFC 9116|security\.txt", "https://alanpruitt.com/.well-known/security.txt"),
            (r"TEN No\. 07-25", "https://www.dol.gov/agencies/eta"),
        ]:
            if re.search(pattern, plain_body, flags=re.I):
                refs.append(ref_url)

        node = {
            "@id": f"{BASE_URL}#{slug}",
            "@type": ["iirds:Topic", "iirds:InformationUnit"],
            "dcterms:identifier": f"ENTRY-{idx:02d}-96",
            "dcterms:title": title,
            "dcterms:date": date_label,
            "iirds:isPartOfPackage": PACKAGE_URN,
            "iirds:has-information-subject": [
                {"@id": f"https://webcognita.com/vocab/{t}"} for t in tags
            ],
            "iirds:has-role": [
                {"@id": "https://webcognita.com/vocab/role/contracting-officer"},
                {"@id": "https://webcognita.com/vocab/role/ada-coordinator"},
                {"@id": "https://webcognita.com/vocab/role/curriculum-architect"},
            ],
        }
        if refs:
            node["iirds:has-external-reference"] = sorted(set(refs))
        items.append(node)
    return items


def main() -> None:
    inline = parse_articles(STATIC_INDEX.read_text(encoding="utf-8"))
    archived = parse_articles(STATIC_ARCHIVE.read_text(encoding="utf-8"))
    all_nodes = inline + archived
    all_nodes.sort(key=lambda n: n["dcterms:identifier"])

    graph = {
        "@context": {
            "iirds": "http://iirds.tekom.de/iirds#",
            "dcterms": "http://purl.org/dc/terms/",
            "prov": "http://www.w3.org/ns/prov#",
            "skos": "http://www.w3.org/2004/02/skos/core#",
        },
        "@id": PACKAGE_URN,
        "@type": ["iirds:Package", "iirds:Document"],
        "dcterms:title": "Master Research Log: Curriculum as Code (CaC), CaaS & Compliance as Code (2026 Compendium — 96 Entries)",
        "dcterms:creator": "Alan Pruitt (Webcognita LLC)",
        "dcterms:dateModified": "2026-12-30",
        "dcterms:hasFormat": "https://alanpruitt.com/docs/CaC_and_CaaS_Master_Research_Log_2026_Compendium.pdf",
        "prov:wasGeneratedBy": {
            "@type": "prov:Activity",
            "dcterms:description": "veraPDF 1.30.4 ISO 14289-1 (PDF/UA-1) — 106/106 rules, 1,175,000 checks, 0 errors",
        },
        "iirds:has-topic-count": len(all_nodes),
        "@graph": all_nodes,
    }

    OUT_STATIC.write_text(json.dumps(graph, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    shutil.copy2(OUT_STATIC, OUT_MIRROR)
    print(f"SUCCESS: Wrote {len(all_nodes)} iiRDS 1.3 nodes to {OUT_STATIC} ({OUT_STATIC.stat().st_size:,} bytes) and mirrored to {OUT_MIRROR}.")


if __name__ == "__main__":
    main()
