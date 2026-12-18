#!/usr/bin/env python3
"""
Generate and verify minimal EPUB 3.3 test fixtures for European Accessibility Act
(EAA) and EPUB Accessibility 1.1 compliance testing.

Outputs:
  - samples/valid-eaa-compliant.epub
  - samples/broken-missing-eaa-metadata.epub

Zero third-party dependencies (Python 3.8+ standard library only).
"""

from __future__ import annotations

import base64
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SAMPLES_DIR = ROOT_DIR / "samples"

# Minimal valid 1x1 RGB PNG (67 bytes) used as an embedded sample diagram image.
SAMPLE_PNG_BYTES = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
)

CONTAINER_XML = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/package.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""

MAIN_CSS = """body {
  font-family: Georgia, "Times New Roman", serif;
  line-height: 1.6;
  margin: 1.5rem;
  color: #1a1a1a;
  background-color: #ffffff;
}

h1, h2, h3 {
  line-height: 1.3;
  color: #111111;
}

a {
  color: #0b57d0;
  text-decoration: underline;
}

a:focus {
  outline: 2px solid #0b57d0;
  outline-offset: 2px;
}

figure {
  margin: 1.25rem 0;
}

table {
  border-collapse: collapse;
  width: 100%;
  margin: 1rem 0;
}

th, td {
  border: 1px solid #595959;
  padding: 0.5rem;
  text-align: left;
}
"""

VALID_OPF = """<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf"
         version="3.0"
         unique-identifier="pub-id"
         xml:lang="en"
         prefix="a11y: http://www.idpf.org/epub/vocab/package/a11y/#">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">urn:uuid:3b6d4c92-8b9a-4e0e-a7a1-202600000001</dc:identifier>
    <dc:title>EAA Compliant EPUB 3.3 Minimal Fixture</dc:title>
    <dc:language>en</dc:language>
    <dc:creator>BrightGrid Studio</dc:creator>
    <dc:publisher>BrightGrid Studio</dc:publisher>
    <meta property="dcterms:modified">2026-06-01T00:00:00Z</meta>

    <!-- EPUB Accessibility 1.1 / Schema.org Discovery Metadata -->
    <meta property="schema:accessMode">textual</meta>
    <meta property="schema:accessMode">visual</meta>
    <meta property="schema:accessModeSufficient">textual</meta>
    <meta property="schema:accessibilityFeature">structuralNavigation</meta>
    <meta property="schema:accessibilityFeature">tableOfContents</meta>
    <meta property="schema:accessibilityFeature">alternativeText</meta>
    <meta property="schema:accessibilityFeature">readingOrder</meta>
    <meta property="schema:accessibilityHazard">none</meta>
    <meta property="schema:accessibilitySummary">This minimal test fixture conforms to EPUB Accessibility 1.1 and WCAG 2.1 Level AA. It includes structured headings, language declarations, landmarks navigation, and alternative text for all informative images.</meta>
    <meta property="dcterms:conformsTo">EPUB Accessibility 1.1 - WCAG 2.1 Level AA</meta>
    <meta property="a11y:certifiedBy">BrightGrid Studio</meta>
  </metadata>
  <manifest>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
    <item id="chapter1" href="chapter1.xhtml" media-type="application/xhtml+xml"/>
    <item id="css" href="styles/main.css" media-type="text/css"/>
    <item id="diagram" href="images/diagram.png" media-type="image/png"/>
  </manifest>
  <spine>
    <itemref idref="chapter1"/>
  </spine>
</package>
"""

VALID_NAV_XHTML = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops"
      xml:lang="en"
      lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Table of Contents</title>
  <link rel="stylesheet" type="text/css" href="styles/main.css"/>
</head>
<body>
  <nav epub:type="toc" id="toc" role="doc-toc" aria-labelledby="toc-heading">
    <h1 id="toc-heading">Table of Contents</h1>
    <ol>
      <li><a href="chapter1.xhtml">Chapter 1: Accessible EPUB Structure</a></li>
    </ol>
  </nav>
  <nav epub:type="landmarks" id="landmarks" aria-labelledby="landmarks-heading">
    <h2 id="landmarks-heading">Landmarks</h2>
    <ol>
      <li><a epub:type="toc" href="nav.xhtml#toc">Table of Contents</a></li>
      <li><a epub:type="bodymatter" href="chapter1.xhtml">Start of Content</a></li>
    </ol>
  </nav>
</body>
</html>
"""

VALID_CHAPTER1_XHTML = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops"
      xml:lang="en"
      lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>Chapter 1: Accessible EPUB Structure</title>
  <link rel="stylesheet" type="text/css" href="styles/main.css"/>
</head>
<body>
  <main role="main">
    <section epub:type="chapter" role="doc-chapter" aria-labelledby="ch1-title">
      <h1 id="ch1-title">Chapter 1: Accessible EPUB Structure</h1>
      <p>
        This sample chapter demonstrates core structural requirements for the
        European Accessibility Act (EAA) and EPUB Accessibility 1.1: explicit
        document language attributes, sequential heading levels, accessible
        tables, and meaningful alternative text.
      </p>

      <h2>1.1 Informative Figure with Alternative Text</h2>
      <figure>
        <img src="images/diagram.png"
             alt="Workflow diagram illustrating EPUB 3 accessibility checks from OPF metadata verification to screen-reader navigation testing"/>
        <figcaption>Figure 1: Minimal diagram placeholder with descriptive alternative text.</figcaption>
      </figure>

      <h2>1.2 Structured Reference Table</h2>
      <table>
        <caption>Key Schema.org Accessibility Metadata Properties</caption>
        <thead>
          <tr>
            <th scope="col">Property</th>
            <th scope="col">Purpose</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>schema:accessMode</td>
            <td>Declares sensory modes required to consume the publication.</td>
          </tr>
          <tr>
            <td>schema:accessibilityHazard</td>
            <td>States whether flashing, motion simulation, or sound hazards exist.</td>
          </tr>
        </tbody>
      </table>

      <p>
        For full specification details, review the
        <a href="https://www.w3.org/TR/epub-a11y-11/">W3C EPUB Accessibility 1.1 specification</a>.
      </p>
    </section>
  </main>
</body>
</html>
"""

BROKEN_OPF = """<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf"
         version="3.0"
         unique-identifier="pub-id">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">urn:uuid:3b6d4c92-8b9a-4e0e-a7a1-202600000002</dc:identifier>
    <dc:title>Broken EAA Fixture (Missing Accessibility Metadata)</dc:title>
    <dc:language>en</dc:language>
    <meta property="dcterms:modified">2026-06-01T00:00:00Z</meta>
    <!-- Intentionally missing schema:accessMode, accessModeSufficient,
         accessibilityFeature, accessibilityHazard, accessibilitySummary,
         and dcterms:conformsTo -->
  </metadata>
  <manifest>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
    <item id="chapter1" href="chapter1.xhtml" media-type="application/xhtml+xml"/>
    <item id="css" href="styles/main.css" media-type="text/css"/>
    <item id="diagram" href="images/diagram.png" media-type="image/png"/>
  </manifest>
  <spine>
    <itemref idref="chapter1"/>
  </spine>
</package>
"""

BROKEN_NAV_XHTML = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops">
<head>
  <meta charset="UTF-8"/>
  <title>Contents</title>
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>Contents</h1>
    <ol>
      <li><a href="chapter1.xhtml">Chapter 1</a></li>
    </ol>
  </nav>
  <!-- Intentionally missing epub:type="landmarks" navigation -->
</body>
</html>
"""

BROKEN_CHAPTER1_XHTML = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
  <meta charset="UTF-8"/>
  <title></title>
  <link rel="stylesheet" type="text/css" href="styles/main.css"/>
</head>
<body>
  <!-- Intentionally missing xml:lang/lang, missing alt, heading jump h1 -> h3, generic link text -->
  <h1>Chapter 1: Intentional Accessibility Failures</h1>
  <p>
    This fixture omits required EPUB Accessibility 1.1 metadata and introduces
    common markup regressions so QA engineers and publishers can verify their
    validation pipelines.
  </p>

  <h3>Skipped Heading Level (h1 directly to h3)</h3>
  <p>
    Below is an image without an alt attribute:
  </p>
  <p>
    <img src="images/diagram.png"/>
  </p>
  <p>
    For more details, <a href="https://www.w3.org/TR/epub-a11y-11/">click here</a>.
  </p>
</body>
</html>
"""


def write_epub(output_path: Path, files: dict[str, bytes | str]) -> None:
    """Create a deterministic EPUB archive with uncompressed mimetype first."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fixed_date_time = (2026, 6, 1, 0, 0, 0)

    with zipfile.ZipFile(output_path, "w") as zf:
        # EPUB OCF requirement: mimetype MUST be first, stored uncompressed, no extra field.
        mime_info = zipfile.ZipInfo("mimetype", date_time=fixed_date_time)
        mime_info.compress_type = zipfile.ZIP_STORED
        zf.writestr(mime_info, b"application/epub+zip")

        for rel_path, content in files.items():
            info = zipfile.ZipInfo(rel_path, date_time=fixed_date_time)
            info.compress_type = zipfile.ZIP_DEFLATED
            data = content.encode("utf-8") if isinstance(content, str) else content
            zf.writestr(info, data)


def verify_epub(epub_path: Path, expect_eaa_compliant: bool) -> list[str]:
    """Verify ZIP container integrity, XML/XHTML well-formedness, and EAA assertions."""
    errors: list[str] = []
    if not epub_path.exists():
        return [f"Missing file: {epub_path}"]

    with zipfile.ZipFile(epub_path, "r") as zf:
        bad_file = zf.testzip()
        if bad_file is not None:
            errors.append(f"Corrupt ZIP entry: {bad_file}")

        infos = zf.infolist()
        if not infos or infos[0].filename != "mimetype":
            errors.append("First ZIP entry is not 'mimetype'")
        else:
            if infos[0].compress_type != zipfile.ZIP_STORED:
                errors.append("'mimetype' entry must be stored uncompressed (ZIP_STORED)")
            if zf.read("mimetype") != b"application/epub+zip":
                errors.append("'mimetype' content does not equal 'application/epub+zip'")

        names = set(zf.namelist())
        if "META-INF/container.xml" not in names:
            errors.append("Missing META-INF/container.xml")
            return errors

        # Parse all XML / OPF / XHTML files to ensure strict XML well-formedness.
        parsed_docs: dict[str, ET.Element] = {}
        for name in sorted(names):
            if name.endswith((".xml", ".opf", ".xhtml")):
                try:
                    parsed_docs[name] = ET.fromstring(zf.read(name))
                except ET.ParseError as exc:
                    errors.append(f"XML parse error in {name}: {exc}")

        if "OEBPS/package.opf" not in parsed_docs:
            errors.append("Missing or unparseable OEBPS/package.opf")
            return errors

        opf = parsed_docs["OEBPS/package.opf"]
        meta_props = {
            elem.attrib.get("property")
            for elem in opf.iter()
            if elem.tag.endswith("}meta") and "property" in elem.attrib
        }
        required_schema_props = {
            "schema:accessMode",
            "schema:accessModeSufficient",
            "schema:accessibilityFeature",
            "schema:accessibilityHazard",
            "schema:accessibilitySummary",
        }

        if expect_eaa_compliant:
            missing_props = sorted(required_schema_props - meta_props)
            if missing_props:
                errors.append(f"Valid fixture missing EAA metadata properties: {missing_props}")

            nav_root = parsed_docs.get("OEBPS/nav.xhtml")
            if nav_root is None:
                errors.append("Valid fixture missing OEBPS/nav.xhtml")
            else:
                epub_types = {
                    elem.attrib.get("{http://www.idpf.org/2007/ops}type")
                    for elem in nav_root.iter()
                    if elem.tag.endswith("}nav")
                }
                if "toc" not in epub_types or "landmarks" not in epub_types:
                    errors.append(f"Valid nav.xhtml missing toc/landmarks (found: {epub_types})")

            ch1_root = parsed_docs.get("OEBPS/chapter1.xhtml")
            if ch1_root is None:
                errors.append("Valid fixture missing OEBPS/chapter1.xhtml")
            else:
                xml_lang = ch1_root.attrib.get("{http://www.w3.org/XML/1998/namespace}lang")
                if xml_lang != "en":
                    errors.append(f"Valid chapter1.xhtml missing xml:lang='en' (found: {xml_lang})")
                imgs = [el for el in ch1_root.iter() if el.tag.endswith("}img")]
                if not imgs or any(not (img.attrib.get("alt") or "").strip() for img in imgs):
                    errors.append("Valid chapter1.xhtml must contain <img> with non-empty alt text")
        else:
            present_schema = sorted(required_schema_props & meta_props)
            if present_schema:
                errors.append(
                    f"Broken fixture unexpectedly contains EAA metadata: {present_schema}"
                )
            ch1_root = parsed_docs.get("OEBPS/chapter1.xhtml")
            if ch1_root is not None:
                if "{http://www.w3.org/XML/1998/namespace}lang" in ch1_root.attrib:
                    errors.append("Broken fixture unexpectedly includes xml:lang on chapter1.xhtml")
                imgs = [el for el in ch1_root.iter() if el.tag.endswith("}img")]
                if not imgs or any("alt" in img.attrib for img in imgs):
                    errors.append("Broken fixture must contain an <img> missing the alt attribute")

    return errors


def main() -> int:
    valid_path = SAMPLES_DIR / "valid-eaa-compliant.epub"
    broken_path = SAMPLES_DIR / "broken-missing-eaa-metadata.epub"

    write_epub(
        valid_path,
        {
            "META-INF/container.xml": CONTAINER_XML,
            "OEBPS/package.opf": VALID_OPF,
            "OEBPS/nav.xhtml": VALID_NAV_XHTML,
            "OEBPS/chapter1.xhtml": VALID_CHAPTER1_XHTML,
            "OEBPS/styles/main.css": MAIN_CSS,
            "OEBPS/images/diagram.png": SAMPLE_PNG_BYTES,
        },
    )

    write_epub(
        broken_path,
        {
            "META-INF/container.xml": CONTAINER_XML,
            "OEBPS/package.opf": BROKEN_OPF,
            "OEBPS/nav.xhtml": BROKEN_NAV_XHTML,
            "OEBPS/chapter1.xhtml": BROKEN_CHAPTER1_XHTML,
            "OEBPS/styles/main.css": MAIN_CSS,
            "OEBPS/images/diagram.png": SAMPLE_PNG_BYTES,
        },
    )

    all_errors: list[str] = []
    for path, expected_compliant in [(valid_path, True), (broken_path, False)]:
        errs = verify_epub(path, expect_eaa_compliant=expected_compliant)
        if errs:
            print(f"[FAIL] {path.name}:")
            for err in errs:
                print(f"  - {err}")
            all_errors.extend(errs)
        else:
            kind = "EAA-compliant" if expected_compliant else "intentional-failure"
            print(f"[PASS] {path.name} ({path.stat().st_size} bytes, {kind} fixture verified)")

    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
