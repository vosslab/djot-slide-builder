# Install

This checkout provides a local Python CLI for compiling extended-Djot source into editable ODP
presentations and ODP-derived PDFs. Run commands from the repository root.

## Requirements

- macOS with Homebrew.
- Python 3.12. Use `source source_me.sh && python3`, including SVG work.
- LibreOffice Impress for ODP output, PDF export, and one-time legacy deck conversion.
- Poppler for PDF inspection tools such as `pdfinfo`.
- Node.js and the locked npm dependencies for MathJax rendering.
- Packages declared in `pip_requirements.txt`, including Pillow, fonttools, and yt-dlp for the
  explicit YouTube-slide tool.

`Brewfile` declares Python 3.12, Node.js, Poppler, librsvg, and LibreOffice. `rsvg-convert` from
librsvg rasterizes large SVG components for ODP export. The normal compiler uses
saved local assets and does not need network access. The YouTube, weather, and podcast helpers
fetch external content only when explicitly invoked.

## Install tools

```bash
brew bundle
source source_me.sh && python3 -m pip install -r pip_requirements.txt
npm ci
```

`npm ci` installs MathJax and its locked dependencies locally.
Generated equation SVGs are reusable artifacts below `_temp/math/`.

Keep the root `package.json` and `package-lock.json` dependency entries for `@mathjax/src` at
`>=4.1.3`; do not restore the older `^4.0.0` range. Keep the root `@xmldom/xmldom` override at
`>=0.9.12` when regenerating the lockfile.

## Optional artwork authoring and fonts

Artwork authoring tools are optional: install or set up a tool only when creating or regenerating
its kind of figure. The [Biochemistry image tools](slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) guide
describes `goodsell-oxillustrate-rs` (`illustrate`) for rendering PDB structures to WebP, Ferrum
Chemical Forge for chemical-structure SVGs including Fischer and Haworth projections, Protein
Structure Animator for protein rotations, and SVG Creative Tools for biological diagrams including
membranes and cells. Available setup links are provided there; setup instructions are not linked
for every tool. Finished artwork can be copied into this checkout without installing those tools.
Use the [image replacement checklist](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when selecting
artwork for a deck.
Use figures in their tools' natural output. In ODP, keep authored slide text editable above
transparent objects and slide objects movable; labels integral to a figure can remain in its image.
PDF is for viewing. The slide build itself still needs the requirements above, including librsvg
for large SVG components.

Install all four faces of Atkinson Hyperlegible Next and Mono if you view or export artwork
that uses these fonts. The bundled TTFs and their notices remain in
[assets/fonts/](../assets/fonts/).

## Optional strict Djot gate

Project lint runs without external Djot software. A separate source-acceptance gate currently
uses Jotdown 0.10.0 on `PATH`; this is the recorded accepted version, not a claim that newer
versions are supported. Install it only when that gate is needed:

```bash
cargo install jotdown --version 0.10.0 --locked --features cli
source source_me.sh && jotdown --version
```

Rust and Cargo are needed only for this optional command.

## Verify install

```bash
source source_me.sh && python3 deck_tools.py --help
```

## Local course links

Keep private Discord and Zoom URLs in the ignored root file `course_links.local.yaml`; do not put
them in tracked Djot. Use `{{course_url:key}}` in a deck, with keys selected from its
`color-theme`. Public URLs remain directly in tracked source. A missing local configuration,
referenced key, or invalid HTTPS URL stops a build that needs it.

```yaml
genetics:
  discord: https://example.org/genetics-invite
  zoom_short: https://example.org/meeting
biotechnology:
  discord: https://example.org/biotech-invite
  office_hours: https://example.org/office-hours
  zoom_short: https://example.org/office-hours
  zoom: https://example.org/biotech-meeting?pwd=example
```

Biotechnology's Class Zoom slide is in the ignored
`biotech/evergreen/class_zoom.local.djot`. It displays the full clickable
`{{course_url:zoom}}` with the matching meeting ID and password. Build its phone QR
with `qr_generate.py` in `~/nsh/qr-code-generator`, using the same full join URL,
`--foreground '#0B5CFF' --background transparent --style rounded`, and
`--logo /path/to/zoom-wordmark.png` with the official wordmark.
Use the PNG from the [Zoom media kit](https://www.zoom.com/en/about/media-kit/).
Verify that the image scans to the configured join URL, then save it as
`biotech/evergreen/assets/class_zoom_qr.png`. Update the credentials and QR together
whenever the class meeting changes.

Copy the local YAML, Djot fragment, and QR image separately when setting up another checkout. Distribute
the built ODP and PDF to students through the course's usual channel.

## LibreOffice boundary

Build from Djot sources and supported image assets. For one-time migration, convert trusted,
instructor-owned presentations through the [legacy conversion workflow](USAGE.md#convert-an-existing-deck-to-djot).
Review the resulting Djot before using it in a build. Run any command that can invoke LibreOffice
outside the sandbox on this macOS host. Open only trusted presentations.

See [USAGE.md](USAGE.md) for build, lint, import, and helper commands.

## Known gaps

- [ ] Establish and record compatibility evidence before treating a Jotdown version other than
  0.10.0 as accepted for the strict source gate.
