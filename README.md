# epub-eaa-accessibility-samples

Minimal, deterministic **EPUB 3.3 test fixtures** and an operational checklist for testing **European Accessibility Act (EAA)** and **W3C EPUB Accessibility 1.1 (WCAG 2.1 Level AA)** validation pipelines.

Maintained by **BrightGrid Studio** under the MIT License.

---

## What Is Included

| File | Description | Expected Audit Result |
| --- | --- | --- |
| [`samples/valid-eaa-compliant.epub`](samples/valid-eaa-compliant.epub) | Minimal valid EPUB 3.3 archive with uncompressed `mimetype` first, full Schema.org accessibility metadata (`accessMode`, `accessModeSufficient`, `accessibilityFeature`, `accessibilityHazard`, `accessibilitySummary`), `dcterms:conformsTo`, `toc` + `landmarks` navigation, `xml:lang`/`lang`, sequential headings, accessible table markup, and meaningful image `alt` text. | **PASS** (baseline reference fixture) |
| [`samples/broken-missing-eaa-metadata.epub`](samples/broken-missing-eaa-metadata.epub) | Syntactically parseable EPUB 3 archive intentionally missing all `schema:*` discovery metadata, `landmarks` nav, `xml:lang`/`lang`, non-empty `<title>`, image `alt` attribute, sequential headings (`<h1>` → `<h3>`), and descriptive link text. | **FAIL** (negative regression fixture) |
| [`scripts/generate_samples.py`](scripts/generate_samples.py) | Zero-dependency Python 3 script that deterministically builds and verifies both `.epub` archives (ZIP OCF order, `ZIP_STORED` mimetype, strict XML/XHTML parsing, and fixture assertions). | Reproducible build + self-check |
| [`CHECKLIST.md`](CHECKLIST.md) | Practical engineering checklist covering EPUB 3 package integrity, Schema.org metadata, navigation, semantics, images, CSS reflowability, and QA workflow. | Reference documentation |

---

## Reproducing & Verifying Locally

Requires Python 3.8+ (standard library only, no third-party packages):

```bash
python3 scripts/generate_samples.py
```

Expected output:

```text
[PASS] valid-eaa-compliant.epub (... bytes, EAA-compliant fixture verified)
[PASS] broken-missing-eaa-metadata.epub (... bytes, intentional-failure fixture verified)
```

---

## Tools for Testing These Fixtures

You can run both sample `.epub` files through standard EPUB validation and accessibility tools to verify that your QA pipeline detects missing EAA metadata and structural defects:

- **[EPUBCheck](https://github.com/w3c/epubcheck)** — Official W3C conformance checker for EPUB 3 package and XHTML validity.
- **[Ace by DAISY](https://github.com/daisy/ace)** — Open-source EPUB accessibility checker developed by the DAISY Consortium.
- **[Thorium Reader](https://github.com/edrlab/thorium-desktop)** — Open-source desktop reading system by EDRLab for manual keyboard, typography, and screen-reader testing.
- **[EpubBeacon](https://epubbeacon.pages.dev/)** — Free, browser-based client-side EPUB EAA accessibility inspector (runs 100% locally in your browser with no file uploads) for quick metadata and structural spot checks.

---

## Contributing

Issues and pull requests adding focused, minimal EPUB 3 accessibility edge-case fixtures (e.g., MathML, `page-list`, SVG fallback, or multi-language inline spans) are welcome. Please keep generated fixtures small, deterministic, and free of copyrighted text or third-party assets.

## License

MIT License — see [`LICENSE`](LICENSE) for details.
