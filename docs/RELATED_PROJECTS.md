# Related projects

This guide points visitors to Djot, a standalone Djot-to-HTML renderer, and a
text-authored presentation alternative.

## Confirmed related projects

### Djot

- Relationship: Upstream source language
- Link: https://djot.net/
- Why visitors may care: Djot supplies the document-language foundation
  for the concise, hard-wrap-friendly source that this project extends into
  editable lecture slides.
- Evidence: Djot's official project describes a light markup language and its
  implementations. This repository explicitly selects Djot as its
  source-language foundation.

### Jotdown

Jotdown is a Djot parser with a standalone CLI for rendering Djot to HTML.
This project's `deck_tools.py lint` checks presentation sources directly.
[Jotdown documentation](https://docs.rs/jotdown/latest/jotdown/)

## Possible related projects

### Quarto presentations

- Relationship: Direct alternative
- Link: https://quarto.org/docs/presentations/
- Why visitors may care: Quarto offers another text-authored presentation
  workflow for instructors and technical authors who need RevealJS,
  PowerPoint, or Beamer output.
- Evidence: Quarto's official presentation guide documents Markdown slide
  authoring and its RevealJS, PowerPoint, and Beamer presentation formats.
- Confidence: Medium

## Evidence notes

Djot and Jotdown are related through the source language. Quarto offers a
similar authoring workflow with its own output formats.
