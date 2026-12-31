#!/usr/bin/env python3
"""
Update alanpruitt.com/research-log/ for the 2026 Year-End Wrap-Up (92 -> 96 entries).
Prepends 4 December 2026 entries, shifts the bottom 4 inline entries to entries-archive.html,
re-indexes all 96 entries + APA 7 drawers, bumps counters/dates, and mirrors to root research-log/.
"""
from __future__ import annotations

import html as html_lib
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC_INDEX = ROOT / "static" / "research-log" / "index.html"
STATIC_ARCHIVE = ROOT / "static" / "research-log" / "entries-archive.html"
MIRROR_DIR = ROOT / "research-log"

NEW_ENTRIES = [
    {
        "slug": "december-28-2026-year-end-capstone-vets-who-code-openacr-cls-0-lighthouse-100",
        "tags": "compliance-as-code cac",
        "pills": ["Compliance as Code", "Curriculum as Code (CaC)"],
        "title": "December 28, 2026 — 2026 Year-End Capstone: Vets Who Code Portfolio Audit (Passes 1–4), OpenACR Machine-Readable Conformance, CLS=0 Pre-Paint Header Fix &amp; 100/100/100/100 Lighthouse Verification",
        "body": """<p>On this date, I completed the 2026 Year-End production hardening pass across <code>alanpruitt.com</code> and <code>www.webcognita.com</code> using the <code>vetswhocode.io/portfolio-checklist</code> benchmark for Federal and SLED procurement audiences, achieving sustained <strong>100/100/100/100 Lighthouse</strong> scores and zero Cumulative Layout Shift (<code>CLS=0</code>).</p>
<p><strong>1. Federal &amp; SLED Procurement UX Refactor (Passes 1–4):</strong></p>
<ul>
  <li><strong>Classification:</strong> Compliance as Code / Federal &amp; SLED Procurement Readiness</li>
  <li><strong>Key Mechanism:</strong> Streamlined site architecture to a 6-link Federal/SLED navigation bar with a mission-led hero, two-path audience fork, CO/COR memo benchmark framing, and Top 3 Flagship tiering. Removed legacy Hebrew UI toggles to tighten crawl and navigation parity.</li>
  <li><strong>Fast-Track Purchasing Grounding:</strong> Surfaced Webcognita LLC&apos;s City of Yuma 2027 Business License (<code>#SERV-053311-12-2026</code>) and the updated federal micro-purchase threshold (<code>$15,000</code> under FAC 2025-06) directly inside the procurement intake path.</li>
</ul>
<p><strong>2. Machine-Readable Conformance &amp; AI Discovery Sync:</strong></p>
<ul>
  <li><strong>Classification:</strong> Curriculum as Code / Automated Performance &amp; Conformance Telemetry</li>
  <li><strong>Core Architecture:</strong> Linked <code>webcognita-platform.openacr.yaml</code> directly from the public accessibility surface, pinned canonical WCAG 2.2 AA and iiRDS 1.3 (<code>https://www.iirds.org/materials/version-13</code>) reference URLs inside <code>llms.txt</code>, and resolved desktop header layout shift via pre-paint sizing rules verified by Playwright and Axe-core.</li>
</ul>
<h4><strong>4. Instructional Design Role Evolution</strong></h4>
<ul>
  <li><strong>Archetype Shift:</strong> Static Portfolio Maintainer &rarr; <em>Procurement-Ready Accessibility &amp; AI Systems Architect</em> (treat public conformance artifacts like OpenACR YAML and <code>llms.txt</code> as versioned CI/CD outputs, not post-hoc PDFs).</li>
</ul>""",
    },
    {
        "slug": "december-20-2026-iso-14289-1-pdf-ua-1-verapdf-106-106-accessibility-ledger",
        "tags": "compliance-as-code cac",
        "pills": ["Compliance as Code", "Curriculum as Code (CaC)"],
        "title": "December 20, 2026 — ISO 14289-1 (PDF/UA-1) 100% Fleet Enforcement (veraPDF 106/106) &amp; Live /accessibility/#pdfua-ledger Audit Surface",
        "body": """<p>On this date, I enforced deterministic <strong>ISO 14289-1 (PDF/UA-1)</strong> conformance across every downloadable document asset hosted on <code>alanpruitt.com</code>, validating <strong>106/106 PDFs</strong> through <code>veraPDF</code> and publishing the live public audit surface at <code>/accessibility/#pdfua-ledger</code>.</p>
<p><strong>1. Automated PDF/UA-1 Remediation &amp; Gate:</strong></p>
<ul>
  <li><strong>Classification:</strong> Compliance as Code / Document Accessibility &amp; ADA Title II Readiness</li>
  <li><strong>Key Mechanism:</strong> Verified structural tag trees, reading order, Unicode mappings, natural language declarations, and table header associations across all 106 portfolio, essay compendium, and OER PDFs using <code>veraPDF</code>.</li>
</ul>
<p><strong>2. Transparent Conformance Ledger (<code>/accessibility/#pdfua-ledger</code>):</strong></p>
<ul>
  <li><strong>Classification:</strong> Compliance as Code / Public Verification Telemetry</li>
  <li><strong>Core Architecture:</strong> Exposed per-document pass status directly on <code>alanpruitt.com/accessibility/#pdfua-ledger</code> so procurement officers, librarians, and ADA coordinators can audit asset-level conformance without requesting private VPATs.</li>
</ul>
<h4><strong>4. Instructional Design Role Evolution</strong></h4>
<ul>
  <li><strong>Archetype Shift:</strong> Ad-Hoc Document Exporter &rarr; <em>PDF/UA-1 Compliance-as-Code Engineer</em> (zero untagged PDFs reach production once deterministic validation gates run before publish).</li>
</ul>""",
    },
    {
        "slug": "december-12-2026-govcon-trust-posture-rfc-9116-security-txt-sam-gov-schema-org",
        "tags": "compliance-as-code caas",
        "pills": ["Compliance as Code", "Curriculum as a Service (CaaS)"],
        "title": "December 12, 2026 — Federal/GovCon Trust &amp; Security Posture: RFC 9116 /.well-known/security.txt, SAM.gov Entity Grounding (UEI: EZ34U9KNJA17 / CAGE: 4ZCN6) &amp; Schema.org Entity Graph",
        "body": """<p>On this date, I hardened the machine-verifiable institutional identity and security posture of <code>alanpruitt.com</code> and <code>www.webcognita.com</code> for federal, tribal, and higher-education contracting officers ahead of the Arizona Procurement Portal Round 5 submission (<code>BPM007864</code>).</p>
<p><strong>1. Security Disclosure &amp; Contracting Identity Standards:</strong></p>
<ul>
  <li><strong>Classification:</strong> Compliance as Code / Security &amp; Procurement Identity</li>
  <li><strong>Key Mechanism:</strong> Published <code>/.well-known/security.txt</code> compliant with <strong>RFC 9116</strong> alongside updated legal, IP, CV, and contact riders explicitly anchoring Webcognita LLC&apos;s active SAM.gov registration (<code>UEI: EZ34U9KNJA17</code>, <code>CAGE: 4ZCN6</code>).</li>
</ul>
<p><strong>2. Schema.org Knowledge Graph Disambiguation:</strong></p>
<ul>
  <li><strong>Classification:</strong> Curriculum as a Service (CaaS) / Entity SEO &amp; Agentic Discovery</li>
  <li><strong>Core Architecture:</strong> Bound JSON-LD organization and author graphs to authoritative Google Business Profile <code>CID</code> and <code>KGMID</code> identifiers so answer engines and procurement crawlers resolve Webcognita LLC and Alan Pruitt unambiguously.</li>
</ul>
<h4><strong>4. Instructional Design Role Evolution</strong></h4>
<ul>
  <li><strong>Archetype Shift:</strong> Solo Consultant Bio Page &rarr; <em>Machine-Verifiable GovCon Entity Architect</em> (identity, security contacts, and legal riders are encoded for both human reviewers and automated crawlers).</li>
</ul>""",
    },
    {
        "slug": "december-1-2026-q4-sovereign-ai-oer-expansion-essays-39-43-sandboxes-datasets",
        "tags": "cac caas",
        "pills": ["Curriculum as Code (CaC)", "Curriculum as a Service (CaaS)"],
        "title": "December 1, 2026 — Q4 2026 Sovereign AI &amp; OER Ecosystem Expansion: Essays 39–43 (EN + ES), ESSAY_REGISTRY.json, Edge-iNat, CaC Studio, GAIL 2026 (v1.5–v1.7.0), hybrid-rag.dev &amp; 5 Dual-Namespace KIN/HLTH OER Datasets",
        "body": """<p>On this date, I consolidated Q4 2026 ecosystem releases spanning <strong>213 non-merge commits</strong> (<code>5b4148d &rarr; 4727fe6</code>), expanding bilingual Curriculum-as-Code publications, zero-login edge learning sandboxes, and Schema.org OER datasets.</p>
<p><strong>1. Bilingual Thought-Leadership &amp; Policy Alignment:</strong></p>
<ul>
  <li><strong>Classification:</strong> Curriculum as Code (CaC) / Policy &amp; Research Registry</li>
  <li><strong>Key Mechanism:</strong> Published <strong>Essays 39–43</strong> with English and regional Spanish (<code>es-MX</code>) parity, Substack syndication alignment, centralized <code>ESSAY_REGISTRY.json</code> indexing, and policy mapping to <strong>EO 14434</strong> and <strong>U.S. DOL ETA TEN No. 07-25</strong>.</li>
</ul>
<p><strong>2. Open-Access Sandboxes &amp; Dual-Namespace OER Datasets:</strong></p>
<ul>
  <li><strong>Classification:</strong> Curriculum as a Service (CaaS) / Zero-Login Edge Tooling</li>
  <li><strong>Core Architecture:</strong> Shipped and integrated <strong>Edge-iNat</strong> (<code>/edge-inat/</code>), <strong>CaC Studio</strong> (<code>/cac-studio/</code>), <strong>GAIL 2026</strong> (<code>v1.5&ndash;v1.7.0</code>), <strong>hybrid-rag.dev</strong> (<code>/hybrid-rag/</code>), <code>govcon-radar</code>, and <strong>5 Dual-Namespace KIN/HLTH OER <code>Schema.org/Dataset</code> ZIP packages</strong> for portable institutional reuse.</li>
</ul>
<h4><strong>4. Instructional Design Role Evolution</strong></h4>
<ul>
  <li><strong>Archetype Shift:</strong> Single-Course LMS Designer &rarr; <em>Sovereign OER &amp; Edge Sandbox Publisher</em> (packaging open-access labs, datasets, and bilingual essays as portable, zero-login web artifacts).</li>
</ul>""",
    },
]


def build_card(entry: dict, idx: int, total: int) -> str:
    idx_pad = f"{idx:02d}"
    pills_html = " ".join(f'<span class="tag-pill">{p}</span>' for p in entry["pills"])
    in_text = f"(Pruitt, 2026, Entry {idx_pad})"
    plain_title = html_lib.unescape(re.sub(r"<[^>]+>", "", entry["title"]))
    escaped_title = html_lib.escape(plain_title, quote=True)
    full_ref_html = (
        f"Pruitt, A. (2026). {escaped_title} (Entry {idx_pad}). In Master Research Log: "
        f"Curriculum as Code (CaC), Curriculum as a Service (CaaS) &amp; Compliance as Code. "
        f"https://alanpruitt.com/research-log/#{entry['slug']}"
    )
    copy_attr = html_lib.escape(
        f"In-Text Citation (APA 7): {in_text}\n"
        f"APA 7 Reference: Pruitt, A. (2026). {plain_title} (Entry {idx_pad}). In Master Research Log: "
        f"Curriculum as Code (CaC), Curriculum as a Service (CaaS) & Compliance as Code. "
        f"https://alanpruitt.com/research-log/#{entry['slug']}",
        quote=True,
    )
    return f"""
            <article id="{entry['slug']}" class="log-card" data-tags="{entry['tags']}">
              <div class="log-card-meta">
                <span class="entry-index">ENTRY {idx_pad} / {total}</span>
                <div class="tag-group">{pills_html}</div>
                <div class="meta-actions">
                  <button type="button" class="ap-cite-pill" data-cite-toggle="{idx}" data-label-open="Cite APA 7" data-label-close="Hide APA 7" aria-expanded="false" aria-controls="rlog-cite-drawer-{idx}">Cite APA 7</button>
                  <button type="button" class="ap-cite-pill" data-cite-copy-btn="{idx}" data-label-default="Copy APA 7" data-label-copied="Copied APA 7!" data-cite-copy="{copy_attr}" aria-controls="rlog-cite-drawer-{idx}">Copy APA 7</button>
                  <a href="#{entry['slug']}" class="anchor-link" aria-label="Permalink #{idx_pad} — {escaped_title}">Permalink #{idx_pad}</a>
                </div>
              </div>
              <div id="rlog-cite-drawer-{idx}" class="ap-cite-drawer" hidden>
                <div style="margin-bottom: 0.3rem;"><strong>In-Text Citation (APA 7):</strong> <code>{in_text}</code></div>
                <div><strong>Full APA 7 Reference:</strong> {full_ref_html}</div>
              </div>
              <h3 class="entry-title">{entry['title']}</h3>
              <div class="entry-body">
                {entry['body']}
              </div>
            </article>"""


def split_articles(html: str) -> list[str]:
    return re.findall(r'<article\b[^>]*class="log-card"[^>]*>.*?</article>', html, flags=re.S)


def renumber_article(card: str, idx: int, total: int) -> str:
    idx_pad = f"{idx:02d}"
    card = re.sub(r"ENTRY \d+ / \d+", f"ENTRY {idx_pad} / {total}", card)
    card = re.sub(r'data-cite-toggle="\d+"', f'data-cite-toggle="{idx}"', card)
    card = re.sub(r'data-cite-copy-btn="\d+"', f'data-cite-copy-btn="{idx}"', card)
    card = re.sub(r'aria-controls="rlog-cite-drawer-\d+"', f'aria-controls="rlog-cite-drawer-{idx}"', card)
    card = re.sub(r'id="rlog-cite-drawer-\d+"', f'id="rlog-cite-drawer-{idx}"', card)
    card = re.sub(r"Permalink #\d+", f"Permalink #{idx_pad}", card)
    card = re.sub(r"\(Pruitt, 2026, Entry \d+\)", f"(Pruitt, 2026, Entry {idx_pad})", card)
    card = re.sub(r"\(Entry \d+\)", f"(Entry {idx_pad})", card)
    return card


def main() -> None:
    index_html = STATIC_INDEX.read_text(encoding="utf-8")
    archive_html = STATIC_ARCHIVE.read_text(encoding="utf-8")

    if NEW_ENTRIES[0]["slug"] in index_html:
        print("Already updated with 2026 Year-End entries; skipping duplicate prepend.")
        return

    # Extract existing inline (8) and archive (84) articles
    container_pattern = re.compile(
        r'(<div id="entries-container">\s*)(.*?)(\s*</div>\s*<div id="load-more-wrap")',
        flags=re.S,
    )
    m = container_pattern.search(index_html)
    assert m, "Could not locate #entries-container in static/research-log/index.html"

    inline_cards = split_articles(m.group(2))
    archive_cards = split_articles(archive_html)
    assert len(inline_cards) == 8, f"Expected 8 inline cards, found {len(inline_cards)}"
    assert len(archive_cards) == 84, f"Expected 84 archive cards, found {len(archive_cards)}"

    total = len(NEW_ENTRIES) + len(inline_cards) + len(archive_cards)
    assert total == 96, f"Expected 96 total entries, got {total}"

    # Build 4 new cards (01..04) + renumber all 92 existing cards (05..96)
    all_cards: list[str] = []
    for i, entry in enumerate(NEW_ENTRIES, start=1):
        all_cards.append(build_card(entry, i, total))
    for offset, old_card in enumerate(inline_cards + archive_cards, start=len(NEW_ENTRIES) + 1):
        all_cards.append("\n            " + renumber_article(old_card, offset, total))

    new_inline_html = "\n".join(all_cards[:8]) + "\n      "
    new_archive_html = "\n".join(all_cards[8:]) + "\n"

    # Splice new inline cards back into index.html
    updated_index = index_html[: m.start(2)] + new_inline_html + index_html[m.end(2) :]

    # Update counters, labels, date ranges, and JS totalCorpusCount (92 -> 96, 84 -> 88)
    replacements = [
        ("documenting 92 dated analyses", "documenting 96 dated analyses"),
        ("92 chronological engineering analyses", "96 chronological engineering analyses"),
        ("(92 dated technical analyses", "(96 dated technical analyses"),
        ('"temporalCoverage": "2026-05-30/2026-11-08"', '"temporalCoverage": "2026-05-30/2026-12-28"'),
        ('"dateModified": "2026-11-08"', '"dateModified": "2026-12-28"'),
        ("2. Discovery Log (92 Entries)", "2. Discovery Log (96 Entries)"),
        ("MAY&ndash;NOVEMBER 2026", "MAY&ndash;DECEMBER 2026"),
        ('<div class="stat-num">92</div>', '<div class="stat-num">96</div>'),
        ("(May&ndash;Nov 2026)", "(May&ndash;Dec 2026)"),
        ("Reverse-Chronological SSoT &bull; 92 Entries", "Reverse-Chronological SSoT &bull; 96 Entries"),
        ("All (92)", "All (96)"),
        ("Search 92 entries", "Search 96 entries"),
        (
            "Showing latest 8 of 92 chronological engineering entries (scroll, filter, or search to load all 92).",
            "Showing latest 8 of 96 chronological engineering entries (scroll, filter, or search to load all 96).",
        ),
        (
            "Load Remaining 84 Chronological Analyses (All 92 Entries)",
            "Load Remaining 88 Chronological Analyses (All 96 Entries)",
        ),
        (
            "View Remaining 84 Archived Chronological Entries (HTML)",
            "View Remaining 88 Archived Chronological Entries (HTML)",
        ),
        ("const totalCorpusCount = 92;", "const totalCorpusCount = 96;"),
    ]
    for old, new in replacements:
        assert old in updated_index, f"Expected string not found in index.html: {old}"
        updated_index = updated_index.replace(old, new)

    # Validate JSON-LD remains valid JSON
    ld_match = re.search(r'<script type="application/ld\+json">(.*?)</script>', updated_index, flags=re.S)
    assert ld_match, "JSON-LD script block missing"
    json.loads(ld_match.group(1))

    # Write static/research-log/ and mirror to root research-log/
    STATIC_INDEX.write_text(updated_index, encoding="utf-8")
    STATIC_ARCHIVE.write_text(new_archive_html, encoding="utf-8")
    MIRROR_DIR.mkdir(exist_ok=True)
    shutil.copy2(STATIC_INDEX, MIRROR_DIR / "index.html")
    shutil.copy2(STATIC_ARCHIVE, MIRROR_DIR / "entries-archive.html")

    print(
        f"SUCCESS: Updated Research Log to {total} entries "
        f"(8 inline: 01..08, 88 archived: 09..96) and mirrored to root research-log/."
    )


if __name__ == "__main__":
    main()
