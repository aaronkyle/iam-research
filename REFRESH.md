# GitHub research edition refresh

Editorial revision: 15 December 2026. Base commit: `0bd49c13dac12df6e0a6f5ab410ce6c7d96a4c0f`.

The attached proposal is editorial input to this refresh. Its source-checking cautions are reflected in the edition; its recommendations are not treated as new evidence or as instructions to publish unverified claims.

## Implemented

- Replaced the early-project introduction with a question-led reader guide and 22 linked institutional overviews: seven retained folders and fifteen added guides.
- Corrected CAO Board reporting under the 2021 policy, the distinction between World Bank Panel and DRS, EBRD IPAM framing, and EIB’s 2026 policy boundary. Kept the WBG integration decision, appointment and scheduled leadership start separate from policy effectiveness.
- Rewrote comparisons as compact Markdown reading matrices, with correct-spelling counterparts and historical-path pointers. Removed unsourced institutional rankings and universal claims.
- Added selected Bridge, Mundra and Tanahu narratives, a Yanacocha research guide, methods, coverage, a data model and a source register.
- Repaired the 14-row historical ADB compliance table while preserving both 2017/1 labels. Removed 17 empty PDF targets from the active publication list. Replaced unverified CAO translation links with the inspected official library.
- Replaced scraped inventories and notebook JavaScript in the reading edition with curated evidence guides and an attribution/rights catalogue. Apparent air-quality transcription errors remain explicitly unverified rather than silently corrected.
- Added three original static SVG schematics, accessible text descriptions and equivalent prose/tables. Rendered and visually inspected all three.
- Preserved the original 40 text notes byte-for-byte in `history/0bd49c1/` with a SHA-256 manifest. Kept original HTML, map source, prototype HTML, JavaScript, CSS and image assets unchanged. Catalogued seven saved CAO captures using embedded metadata rather than filename dates.

## Source work and limits

The public web edition’s institutional registry, methods, model and selected project narratives were inspected. Official landing pages and selected policy/report texts were retrieved, including the CAO 2021 policy, EIB 2026 policy and World Bank 7 March 2025 consolidated resolution. The source register separates those observations from earlier web-edition review and unverified linked files.

This is a concise reading edition. It does not reproduce the interactive master dataset or claim exhaustive rendered-view inspection, export unreviewed chart values, or access private archives. A diagram is not a replacement for the governing instrument. The EIB guide records the receipt/registration wording distinction at its policy boundary.

Remaining evidence work is explicitly identified in [coverage](methods/coverage.md): ADB duplicate identifiers, Yanacocha proceeding corrections, historical financing OCR, air-report scientific transcription, marine-source identities, map methods, photo reuse rights and case-level effects. These are research limits; the edition does not label those items as verified results.

## Validation

Run `python scripts/check_reading_edition.py` from the repository root. It checks local Markdown targets and fragments, coverage/source metadata, SVG accessibility metadata, native ADB labels, original-note hashes and unchanged historical assets. Historical Markdown links are excluded from current navigation checks because the snapshot intentionally preserves original bytes.

The revision also rendered 74 active Markdown pages with a temporary Markdown parser, checked 53 tables, retrieved all 43 public web counterpart routes successfully, and visually inspected the introduction at desktop and mobile widths and all three static figures. No application build or GitHub Pages deployment is required.
