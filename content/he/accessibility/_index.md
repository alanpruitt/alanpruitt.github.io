---
title: "הצהרת נגישות ותאימות לתקן ISO 14289-1 (PDF/UA-1)"
date: 2026-11-28T11:00:00-07:00
description: "יומן אימות נגישות דו-שערי (Dual-Gate CI) עבור alanpruitt.com: תקן WCAG 2.2 AA (ניגודיות 9:1 באמצעות pour_audit.py) ותקן מחמיר ISO 14289-1:2014 (PDF/UA-1 באמצעות veraPDF — 106/106 חוקים, 0 שגיאות)."
layout: "single"
---

<style>
  .ap-ci-banner {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    background-color: #0B192C;
    color: #FAFBF7;
    border-radius: 0.75rem;
    padding: 0.95rem 1.15rem;
    margin: 0.75rem 0 1.25rem 0;
  }
  .ap-ci-pill {
    display: inline-flex;
    align-items: center;
    background-color: #FAFBF7;
    color: #0B192C;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.76rem;
    font-weight: 800;
    padding: 0.3rem 0.65rem;
    border-radius: 0.375rem;
    direction: ltr;
    unicode-bidi: isolate;
  }
  .ap-ledger-wrapper {
    overflow: auto;
    max-inline-size: 100%;
    container-type: inline-size;
    margin: 1rem 0 1.5rem 0;
    border: 1.5px solid #0B192C;
    border-radius: 0.75rem;
    background-color: #FFFFFF;
  }
  table.ap-ledger-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 0.85rem;
    background-color: #FFFFFF;
    color: #0B192C;
    margin: 0;
  }
  table.ap-ledger-table caption {
    text-align: start;
    font-weight: 800;
    font-size: 0.86rem;
    background-color: #0B192C;
    color: #FAFBF7;
    padding: 0.75rem 1rem;
  }
  table.ap-ledger-table thead {
    position: sticky;
    inset-block-start: 0;
    z-index: 1;
  }
  table.ap-ledger-table th,
  table.ap-ledger-table td {
    padding: 0.65rem 0.85rem;
    text-align: start;
    vertical-align: top;
    border-block-end: 1px solid #CBD5E1;
    line-height: 1.45;
    background-color: #FFFFFF;
    color: #0B192C;
  }
  table.ap-ledger-table thead th {
    background-color: #E8EEF5;
    color: #0B192C;
    font-weight: 800;
    border-block-end: 2px solid #0B192C;
  }
  table.ap-ledger-table tbody th {
    position: sticky;
    inset-inline-start: 0;
    background-color: #FFFFFF;
    color: #0B192C;
    font-weight: 800;
  }
  .ap-pass-pill {
    display: inline-block;
    background-color: #0B192C;
    color: #FAFBF7;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.74rem;
    font-weight: 800;
    padding: 0.15rem 0.5rem;
    border-radius: 0.25rem;
    white-space: nowrap;
    direction: ltr;
    unicode-bidi: isolate;
  }
  .ap-dl-btn {
    display: inline-flex;
    align-items: center;
    min-block-size: 44px;
    min-inline-size: 44px;
    padding: 0.35rem 0.7rem;
    border: 1.5px solid #0B192C;
    border-radius: 0.45rem;
    background-color: #FAFBF7;
    color: #0B192C;
    font-weight: 700;
    text-decoration: underline;
    text-underline-offset: 2px;
  }
  .ap-dl-btn:hover {
    background-color: #E8EEF5;
    color: #0B192C;
  }
  @container (width < 600px) {
    table.ap-ledger-table,
    table.ap-ledger-table thead,
    table.ap-ledger-table tbody,
    table.ap-ledger-table tr,
    table.ap-ledger-table th,
    table.ap-ledger-table td {
      display: block;
    }
    table.ap-ledger-table thead {
      display: none;
    }
    table.ap-ledger-table tr {
      margin-block-end: 0.75rem;
      border-block-end: 2px solid #0B192C;
    }
    table.ap-ledger-table tbody th {
      position: sticky;
      inset-block-start: 0;
      z-index: 2;
      background-color: #E8EEF5;
    }
    table.ap-ledger-table td:nth-child(2)::before {
      content: var(--label-2) ": ";
      font-weight: 800;
    }
    table.ap-ledger-table td:nth-child(3)::before {
      content: var(--label-3) ": ";
      font-weight: 800;
    }
  }
  .ap-he-scope-zone { position: relative; cursor: pointer; transition: box-shadow 0.15s ease; background-color: #E8EEF5; color: #0B192C; border: 1.5px solid #0B192C; border-inline-start: 5px solid #0B192C; border-radius: 0.65rem; padding: 0.7rem 0.95rem; margin: 0.75rem 0; font-size: 0.82rem; line-height: 1.55; }
  .ap-he-scope-zone:hover, .ap-he-scope-zone:focus-within { box-shadow: 0 0 0 2px #940925; }
  .ap-en-scope-btn { display: inline-flex; align-items: center; justify-content: center; min-block-size: 44px; min-inline-size: 44px; padding: 0.25rem 0.65rem; margin-inline-start: 0.35rem; margin-block-start: 0.25rem; border-radius: 0.375rem; border: 1.5px solid #0B192C; background-color: #FFFFFF; color: #0B192C; font-size: 0.74rem; font-weight: 800; cursor: pointer; text-decoration: underline; }
  .ap-en-scope-btn:hover, .ap-en-scope-btn:focus-visible { background-color: #0B192C; color: #FFFFFF; }
  .ap-en-statutory-modal { position: fixed; inset: auto; margin: 0; width: min(38rem, calc(100vw - 24px)); max-height: calc(100vh - 24px); overflow-y: auto; overscroll-behavior: contain; background-color: #FFFFFF; color: #0B192C; border: 2.5px solid #0B192C; border-inline-start: 6px solid #940925; border-radius: 0.75rem; padding: 1.15rem 1.25rem; box-shadow: 0 18px 42px rgba(11, 25, 44, 0.3); text-align: start; z-index: 9999; }
  .ap-en-statutory-modal::backdrop { display: none !important; background: transparent !important; backdrop-filter: none !important; pointer-events: none !important; }
  @supports not selector(:popover-open) { .ap-en-statutory-modal:not(.is-fallback-open) { display: none; } }
  .ap-en-statutory-close { display: inline-flex; align-items: center; justify-content: center; min-block-size: 44px; min-inline-size: 44px; padding: 0.35rem 0.85rem; border-radius: 0.375rem; border: 1.5px solid #0B192C; background-color: #0B192C; color: #FFFFFF; font-size: 0.78rem; font-weight: 700; cursor: pointer; }
  .ap-en-statutory-close:hover, .ap-en-statutory-close:focus-visible { background-color: #940925; border-color: #940925; color: #FFFFFF; }
</style>

<div id="ap-acc-he-banner" class="ap-he-scope-zone">
  <strong>ברוכים הבאים לבאי כנס <a href="https://machinelearning.co.il/lp-events/genml-2026/" target="_blank" rel="noopener noreferrer" style="color: #0B192C; font-weight: 800; text-decoration: underline;">GenML 2026 (15 בדצמבר)</a> — הבהרת תחולה רגולטורית (<span dir="ltr">15 CFR &sect; 734.7 &bull; Zero-FOCI</span>):</strong>
  <span>Webcognita LLC היא חברה אמריקאית רשומה בבעלות 100% של יוצא צבא ארה"ב (<code dir="ltr">SAM.gov UEI: EZ34U9KNJA17 &bull; CAGE: 4ZCN6</code>). שיתופי פעולה מחקריים ומסחריים בינלאומיים מתבצעים אך ורק על בסיס מתודולוגיות מדע פתוח שפורסמו לציבור (<code dir="ltr">15 CFR &sect; 734.7</code>, <code dir="ltr">CC BY-NC-SA 4.0</code>) וצינורות נגישות מסחריים (<code dir="ltr">COTS / EAR99</code>) — ללא מידע מבוקר יצוא (<code dir="ltr">ITAR/EAR</code>), ללא <code dir="ltr">FCI/CUI</code>, וללא בעלות זרה או קבלנות משנה זרה בחוזי ממשל אמריקאיים.</span>
  <button type="button" id="ap-acc-en-btn" class="ap-en-scope-btn" lang="en" dir="ltr" popovertarget="ap-acc-en-modal" popovertargetaction="show" aria-expanded="false">Hover / View in English (15 CFR &sect; 734.7)</button>
</div>
<div id="ap-acc-en-modal" role="region" class="ap-en-statutory-modal" popover="auto" lang="en" dir="ltr" aria-labelledby="ap-acc-en-title">
  <div style="display: flex; align-items: flex-start; justify-content: space-between; gap: 0.75rem; margin-bottom: 0.65rem; border-bottom: 1.5px solid #CBD5E1; padding-bottom: 0.5rem;">
    <p id="ap-acc-en-title" style="margin: 0; font-size: 0.95rem; font-weight: 800; color: #0B192C; background-color: #FFFFFF;">
      U.S. Statutory, FAR &amp; Export-Control Scope Notice (15 CFR &sect; 734.7 &bull; Zero-FOCI)
    </p>
    <button type="button" id="ap-acc-en-close" class="ap-en-statutory-close" popovertarget="ap-acc-en-modal" popovertargetaction="hide">Close (Esc)</button>
  </div>
  <p style="margin: 0 0 0.5rem 0; font-size: 0.84rem; line-height: 1.55; color: #0B192C; background-color: #FFFFFF;">
    <strong>1. 100% U.S.-Domiciled VOSB (Zero-FOCI):</strong> <strong>Webcognita LLC</strong> (<code>SAM.gov UEI: EZ34U9KNJA17</code> &bull; <code>CAGE: 4ZCN6</code> &bull; <code>1906 S 6th Ave, Yuma, AZ 85364, USA</code>) is wholly owned and controlled by U.S. citizen and USMC / U.S. Army Counterintelligence veteran Alan Pruitt, with zero foreign ownership, control, or subcontracting on U.S. federal or SLED contracts.
  </p>
  <p style="margin: 0 0 0.5rem 0; font-size: 0.84rem; line-height: 1.55; color: #0B192C; background-color: #FFFFFF;">
    <strong>2. Published Open-Science &amp; COTS Boundary (GenML 2026 — Dec. 15):</strong> International collaborations and PDF/UA-1 verification pipelines are strictly limited to published <strong>Open-Science (<code>15 CFR &sect; 734.7</code>, <code>CC BY-NC-SA 4.0</code>)</strong> and <strong>commercial off-the-shelf (<code>COTS / EAR99</code>)</strong> standards (<code>WCAG 2.2 AA</code>, <code>ISO 14289-1 PDF/UA-1</code>, <code>Apache 2.0 Gemma 4</code>).
  </p>
  <p style="margin: 0; font-size: 0.84rem; line-height: 1.55; color: #0B192C; background-color: #FFFFFF;">
    <strong>3. CMMC 2.0 Level 1 Enclave Separation:</strong> Zero <code>ITAR</code> technical data, zero non-public <code>EAR</code> technology, and zero <code>FCI/CUI</code> (<code>FAR 52.204-21</code>) exist on this public web property or cross U.S. borders.
  </p>
</div>
<script>
  (function() {
    const zone = document.getElementById('ap-acc-he-banner');
    const modal = document.getElementById('ap-acc-en-modal');
    const trigger = document.getElementById('ap-acc-en-btn');
    const closeBtn = document.getElementById('ap-acc-en-close');
    if (!zone || !modal || !trigger) return;
    let openTimer = null, closeTimer = null, pinnedByClick = false, touchTs = 0;
    const isOpen = () => { try { if (modal.matches(':popover-open')) return true; } catch (e) {} return modal.classList.contains('is-fallback-open'); };
    const placeBelowZone = () => {
      const r = zone.getBoundingClientRect();
      const w = Math.min(608, window.innerWidth - 24);
      modal.style.width = w + 'px';
      modal.style.left = Math.max(12, Math.min(window.innerWidth - w - 12, Math.round(r.left + (r.width - w) / 2))) + 'px';
      modal.style.top = Math.max(12, Math.min(window.innerHeight - 240, Math.round(r.bottom + 6))) + 'px';
    };
    const openModal = () => { clearTimeout(closeTimer); placeBelowZone(); if (!isOpen()) { if (typeof modal.showPopover === 'function') modal.showPopover(); else modal.classList.add('is-fallback-open'); trigger.setAttribute('aria-expanded', 'true'); } };
    const hideModal = () => { if (isOpen()) { if (typeof modal.hidePopover === 'function') modal.hidePopover(); else modal.classList.remove('is-fallback-open'); trigger.setAttribute('aria-expanded', 'false'); } };
    const scheduleClose = () => { if (pinnedByClick) return; clearTimeout(openTimer); clearTimeout(closeTimer); closeTimer = setTimeout(() => { if (!pinnedByClick) hideModal(); }, 260); };
    zone.addEventListener('touchstart', () => { touchTs = Date.now(); }, { passive: true });
    zone.addEventListener('mouseenter', () => { if (Date.now() - touchTs < 600) return; clearTimeout(closeTimer); openTimer = setTimeout(openModal, 60); });
    zone.addEventListener('mouseleave', () => { if (Date.now() - touchTs < 600) return; scheduleClose(); });
    modal.addEventListener('mouseenter', () => { clearTimeout(closeTimer); });
    modal.addEventListener('mouseleave', () => { if (Date.now() - touchTs < 600) return; scheduleClose(); });
    modal.addEventListener('beforetoggle', (ev) => { if (ev.newState === 'open') placeBelowZone(); });
    trigger.addEventListener('click', () => { pinnedByClick = true; openModal(); });
    modal.addEventListener('toggle', (ev) => { const nowOpen = ev.newState === 'open'; trigger.setAttribute('aria-expanded', String(nowOpen)); if (!nowOpen) pinnedByClick = false; });
    if (closeBtn) closeBtn.addEventListener('click', () => { pinnedByClick = false; hideModal(); trigger.focus(); });
  })();
</script>

<div class="ap-ci-banner">
  <div>
    <strong>אינטגרציה רציפה דו-שערית לפני פרסום (Dual-Gate Pre-Push CI): פעילה</strong><br>
    <span style="font-size: 0.8rem;">שער 1: <code dir="ltr">pour_audit.py</code> (<code dir="ltr">WCAG 2.2 AA &bull; 9:1</code>) &nbsp;|&nbsp; שער 2: <code dir="ltr">pdfua_audit.py</code> + <code dir="ltr">veraPDF 1.30.4</code> (<code dir="ltr">ISO 14289-1 PDF/UA-1</code>)</span>
  </div>
  <span class="ap-ci-pill">PASS &bull; 10/10 PDFs &bull; 106/106 RULES &bull; 0 ERRORS</span>
</div>

## מחויבות לנגישות דיגיטלית הנדסית (Compliance-as-Code)

אלן פרואיט ("Coach Alan") מתכנן ובונה את `alanpruitt.com`, מאגר 42 המאמרים הדו-לשוניים, 11 יישומי ה-PWA, 419 דפי הקורסים ב-Canvas LMS וכל 10 מאמרי המחקר בפורמט PDF כך שיעמדו באופן דטרמיניסטי **בשני** תקני הנגישות המובילים בעולם (הן בתאימות לתקני ארה"ב והן לתקן הבינלאומי המקביל לת"י 5568 / EN 301 549):

* **תקן ADA Title II (`28 CFR Part 35`) וסעיף 508 הפדרלי (`Section 508`)**
* **תקן WCAG 2.2 רמה AA (מגן ניגודיות כפולה `9:1`) ונגישות קוגניטיבית WCAG 3.0 APCA**
* **תקן בינלאומי מחמיר `ISO 14289-1:2014 (PDF/UA-1)`** המאומת אוטומטית באמצעות **`veraPDF 1.30.4`** (מנוע האימות הרשמי של **PAC 2024**) בציון מושלם של **`106/106` חוקים ו-`0` שגיאות**

---

<h2 id="pdfua-ledger">יומן אימות חי דו-שערי (אל תסמכו — אמתו בעצמכם)</h2>

בניגוד לייצוא PDF רגיל העובר בדיקה שטחית ב-Adobe Acrobat אך משאיר מאות אלמנטים גרפיים לא מתויגים, רמות כותרות חסרות או קישורים ללא תיאור לקוראי מסך, כל קובץ PDF באתר זה עובר שער קדם-דחיפה (`pre-push`) מבוסס `pikepdf` + **`veraPDF 1.30.4 (-f ua1)`**. כל חריגה בודדת חוסמת את הפקודה `git push`.

<div tabindex="0" role="region" aria-labelledby="pdfua-ledger-caption-he" class="ap-ledger-wrapper">
  <table class="ap-ledger-table" style="--label-2: 'ציון ביקורת ו-SHA-256'; --label-3: 'הורדת קובץ PDF/UA-1 מאומת';">
    <caption id="pdfua-ledger-caption-he">יומן אימות נגישות WCAG 2.2 AA (9:1) ו-ISO 14289-1 (PDF/UA-1) עבור alanpruitt.com (אומת: 2026-11-28)</caption>
    <thead>
      <tr>
        <th scope="col">פרסום / רכיב מחקר</th>
        <th scope="col">ציון ביקורת ו-SHA-256</th>
        <th scope="col">הורדת קובץ PDF/UA-1 מאומת</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">42 מאמרים, 11 יישומי PWA ו-419 דפי HTML ב-Canvas</th>
        <td><span class="ap-pass-pill">PASS &bull; 0 VIOLATIONS</span><br><code dir="ltr">pour_audit.py</code> (<code dir="ltr">WCAG 2.2 AA &ge;9:1</code>)</td>
        <td><a href="/essays/" class="ap-dl-btn">לעיון בארכיון 42 המאמרים</a></td>
      </tr>
      <tr>
        <th scope="row">נייר עמדה 00: מקור והתפתחות Curriculum-as-Code (2018–2026)</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:9b3497815afc</code></td>
        <td><a href="/docs/Curriculum-as-Code-Origin-and-Evolution-Whitepaper.pdf" download="Curriculum-as-Code-Origin-and-Evolution-Whitepaper_PDFUA1.pdf" class="ap-dl-btn">הורדת Whitepaper 00 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">מסמך 01: AI קליני ריבוני, DOM GraphRAG ו-W3C PROV-O</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:447c29f4ae17</code></td>
        <td><a href="/docs/EXW_S_A_R_v2_2_DOM_GraphRAG_and_PROV_O_Architecture_Brief.pdf" download="EXW_S_A_R_v2_2_DOM_GraphRAG_and_PROV_O_Architecture_Brief_PDFUA1.pdf" class="ap-dl-btn">הורדת Brief 01 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">מדריך 02: מדריך מעבדה לצי הקורסים EXW (גרסה v2.2)</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:df8ada6e15be</code></td>
        <td><a href="/docs/EXW_Course_Fleet_Laboratory_Manual_v2_2.pdf" download="EXW_Course_Fleet_Laboratory_Manual_v2_2_PDFUA1.pdf" class="ap-dl-btn">הורדת מדריך מעבדה 02 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">תיק 03: תיק הצעות קורסי מבוא חדשניים (AWC WPE)</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:bd270246a734</code></td>
        <td><a href="/docs/AWC_WPE_Novel_100_Level_Curriculum_Proposal_Portfolio.pdf" download="AWC_WPE_Novel_100_Level_Curriculum_Proposal_Portfolio_PDFUA1.pdf" class="ap-dl-btn">הורדת תיק קורסים 03 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">מזכר 04: קרן החדשנות 2026 — Project Horizon</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:3f2281117063</code></td>
        <td><a href="/docs/AWC_2026_Innovation_Fund_Project_Horizon_Executive_Memo.pdf" download="AWC_2026_Innovation_Fund_Project_Horizon_Executive_Memo_PDFUA1.pdf" class="ap-dl-btn">הורדת מזכר 04 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">נייר עמדה 05: WCAG 3.0 APCA (100k+ Lux) ולינטינג לקוראי מסך</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:ddbf8b0611b4</code></td>
        <td><a href="/docs/Project_Horizon_WCAG3_APCA_and_Norteno_ScreenReader_White_Paper.pdf" download="Project_Horizon_WCAG3_APCA_and_Norteno_ScreenReader_White_Paper_PDFUA1.pdf" class="ap-dl-btn">הורדת נייר עמדה 05 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">מפרט 06: מעבדת Edge מבודדת וטלמטריה אופטית</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:41e5b6b18d84</code></td>
        <td><a href="/docs/Project_Horizon_Vendor-agnostic_Technical_Specs.pdf" download="Project_Horizon_Vendor-agnostic_Technical_Specs_PDFUA1.pdf" class="ap-dl-btn">הורדת מפרט 06 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">אוגדן 07: יומן מחקר ראשי 2026 (36 עמודים)</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:9f5f8ab880ce</code></td>
        <td><a href="/docs/CaC_and_CaaS_Master_Research_Log_2026_Compendium.pdf" download="CaC_and_CaaS_Master_Research_Log_2026_Compendium_PDFUA1.pdf" class="ap-dl-btn">הורדת אוגדן 07 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">דוח 08: השפעת מערכי נתונים Argon 4 ו-Schema.org</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:1526d59bdc3c</code></td>
        <td><a href="/docs/Argon4_SchemaOrg_Dataset_Impact_on_CaC_and_EXW_Fleet_Report_2026-11-03.pdf" download="Argon4_SchemaOrg_Dataset_Impact_Report_PDFUA1.pdf" class="ap-dl-btn">הורדת דוח נתונים 08 PDF/UA-1</a></td>
      </tr>
      <tr>
        <th scope="row">מדריך 09: מדריך מעריכים — Reclaiming Our Time</th>
        <td><span class="ap-pass-pill">PASS &bull; 106/106 &bull; 0 ERRORS</span><br><code dir="ltr">sha256:dc5d6379f52b</code></td>
        <td><a href="/docs/reclaiming-our-time-evaluator-guide.pdf" download="reclaiming-our-time-evaluator-guide_PDFUA1.pdf" class="ap-dl-btn">הורדת מדריך מעריכים PDF/UA-1</a></td>
      </tr>
    </tbody>
  </table>
</div>

*גם מסמכי הרכש התאגידיים של Webcognita LLC (הצהרת יכולות, קורות חיים מקצועיים ומזכר אבטחת מידע CMMC Level 1) מאומתים בציון `106/106` ב-[יומן הנגישות הדו-שערי של Webcognita LLC](https://www.webcognita.com/accessibility.html#pdfua-ledger).*

---

### אמצעי נגישות ארכיטקטוניים ותמיכה בדו-כיווניות (RTL / LTR)

* **עצי תגיות סמנטיים (HTML ו-ISO 32000-1):** תבניות האתר שומרות על היררכיית כותרות רציפה ללא דילוגים, תמיכה מלאה בכיווניות מימין לשמאל (`dir="rtl"`) ובידוד קטעי קוד ומזהים טכניים (`unicode-bidi: isolate`). בקובצי PDF כל הרשימות מנורמלות למבנה `<LI> -> <LBody>`, כל קישור כולל תיאור נגיש במילון `/Contents`, ואלמנטים דקורטיביים מסומנים כ-`/Artifact`.
* **מגן ניגודיות כפולה (`9:1`):** פי שניים מדרישת הסף של WCAG 2.2 AA (`4.5:1`), ללא אימוג'ים דקורטיביים המשבשים קוראי מסך.
* **משטחי מגע ומקלדת:** כל הכפתורים והקישורים עומדים בגודל מטרה מינימלי של `44 × 44px` עם מסגרת פוקוס ברורה (`:focus-visible`).

---

### עצמאות מחקרית ויצירת קשר

מסגרות הנגישות, הקוד הפתוח (`CC BY-NC-SA 4.0`) והמחקרים באתר זה משקפים מחקר והנדסה עצמאיים של אלן פרואיט ואינם מהווים עמדה רשמית של Arizona Western College או של The University of Arizona. לדיווח על חסם נגישות או לתיאום שיתוף פעולה מחקרי:

**Alan Pruitt**  
דוא"ל: `alan.pruitt@gmail.com` • נושא: `Accessibility Feedback - alanpruitt.com`
