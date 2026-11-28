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
</style>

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
