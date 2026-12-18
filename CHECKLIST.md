# EU European Accessibility Act (EAA) — EPUB 3 Compliance Checklist

This practical checklist summarizes core technical requirements for publishing accessible reflowable EPUB 3 e-books in the European Union under the **European Accessibility Act (Directive (EU) 2019/882)**, aligned with **W3C EPUB Accessibility 1.1** and **WCAG 2.1 Level AA**.

> **Note**: This document is a technical engineering checklist, not legal advice. Publishers should verify distributor-specific requirements (e.g., ONIX metadata feeds, retailer ingestion rules, and national transpositions of Directive (EU) 2019/882).

---

## 1. Container & EPUB Package Integrity

- [ ] **EPUB 3.x format**: Publication uses EPUB 3 (`version="3.0"` in `package.opf`), not legacy EPUB 2.
- [ ] **OCF `mimetype` compliance**: `mimetype` is the first entry in the ZIP container, stored uncompressed (`ZIP_STORED`), with exact ASCII content `application/epub+zip` and no trailing newline.
- [ ] **Valid `META-INF/container.xml`**: Points cleanly to the primary `package.opf`.
- [ ] **EPUBCheck clean**: Passes W3C EPUBCheck with zero fatal errors or schema violations.
- [ ] **No accessibility-blocking DRM**: Technical protection measures do not block assistive technologies (screen readers, braille displays, text-to-speech).

## 2. Schema.org Accessibility Discovery Metadata (`package.opf`)

Every EAA-ready EPUB should declare machine-readable discovery metadata inside `<metadata>` (and mirror it in ONIX Code List 196 where distributed through retail aggregators):

- [ ] `schema:accessMode` — Declares sensory modes used to perceive content (e.g., `textual`, `visual`, `auditory`).
- [ ] `schema:accessModeSufficient` — Declares which single or combined modes allow full comprehension (e.g., `textual` for screen-reader-complete books).
- [ ] `schema:accessibilityFeature` — Lists implemented features (`structuralNavigation`, `tableOfContents`, `alternativeText`, `readingOrder`, `displayTransformability`, `printPageNumbers` if applicable).
- [ ] `schema:accessibilityHazard` — Explicitly declares hazard status (`none`, or `noFlashingHazard`, `noMotionSimulationHazard`, `noSoundHazard`, or specific hazards). Never omit this field.
- [ ] `schema:accessibilitySummary` — Human-readable summary explaining conformance level and any known limitations.
- [ ] `dcterms:conformsTo` — Declares conformance target, e.g. `EPUB Accessibility 1.1 - WCAG 2.1 Level AA`.
- [ ] `a11y:certifiedBy` (and optional `a11y:certifierCredential`) — Identifies the evaluator or publisher performing the accessibility audit.

## 3. Navigation & Wayfinding (`nav.xhtml`)

- [ ] **Complete Table of Contents**: `<nav epub:type="toc" role="doc-toc">` covers all major sections and matches spine order.
- [ ] **Landmarks Navigation**: `<nav epub:type="landmarks">` includes key entry points (`toc`, `bodymatter`, `cover`, `bibliography`, etc.).
- [ ] **Page List (when print equivalent exists)**: `<nav epub:type="page-list" role="doc-pagelist">` maps print page numbers with matching `epub:type="pagebreak"` markers and `dc:source` ISBN in OPF.

## 4. Document Structure & Semantics (XHTML)

- [ ] **Primary language declared**: `<dc:language>` in `package.opf` plus both `xml:lang` and `lang` on every `<html>` root element.
- [ ] **Inline language shifts**: Foreign phrases or quotes carry `xml:lang` and `lang` on the enclosing element (`<span>`, `<blockquote>`, etc.).
- [ ] **Meaningful document `<title>`**: Every spine XHTML document has a non-empty, descriptive `<title>` matching the chapter or section.
- [ ] **Sequential heading hierarchy**: Headings start at `<h1>` per top-level section and do not skip levels (`<h1>` → `<h2>` → `<h3>`, never `<h1>` → `<h3>`).
- [ ] **Logical reading order**: DOM order matches visual reading order without relying on CSS positioning hacks.
- [ ] **Semantic landmarks & DPUB-ARIA**: Use `<main>`, `<section>`, `<aside>`, `<figure>`, `<figcaption>`, and appropriate `epub:type` / `role="doc-*"` attributes.
- [ ] **Accessible tables**: Data tables include `<caption>`, `<thead>`/`<tbody>`, and header cells (`<th scope="col">` or `<th scope="row">`). Avoid tables for visual layout.
- [ ] **Descriptive hyperlinks**: Avoid generic link text like "click here" or "read more"; link text should make sense out of context.

## 5. Images & Non-Text Content

- [ ] **Informative images**: Carry concise, meaningful `alt` text describing the information conveyed (not placeholder filenames like `img01.jpg`).
- [ ] **Complex charts/diagrams**: Provide brief `alt` text plus an extended description in surrounding text, `<figcaption>`, or `<details>`.
- [ ] **Decorative images**: Explicitly marked with empty `alt=""` and `role="presentation"` so screen readers skip them cleanly.
- [ ] **No text trapped in images**: Avoid rasterizing body text, equations, or tables into images when HTML/CSS/MathML can be used.

## 6. Reflowability & Visual Presentation (CSS)

- [ ] **Reflowable by default**: Avoid fixed-layout (`pre-paginated`) unless the publication's visual layout is essential to comprehension.
- [ ] **Relative typography**: Use relative units (`em`, `rem`, `%`) so users can resize text up to 200%+ without overlap or clipping.
- [ ] **Color contrast**: Body text meets WCAG AA contrast ratio (at least 4.5:1 for normal text, 3:1 for large text) and does not break in reading-system dark/sepia themes.
- [ ] **No color-only cues**: Status, emphasis, or chart series are not conveyed solely by color.

## 7. Recommended QA Verification Sequence

1. Run **EPUBCheck** to confirm EPUB 3.3 package & XHTML validity.
2. Run **Ace by DAISY** (or a local browser inspector) to flag missing Schema.org metadata, `alt` text, heading jumps, and contrast issues.
3. Review the generated report manually—automated tools cannot judge whether `alt` text or reading order is semantically accurate.
4. Spot-check in **Thorium Reader** with keyboard navigation, font scaling, high-contrast/dark themes, and a screen reader (NVDA, VoiceOver, or Orca).
