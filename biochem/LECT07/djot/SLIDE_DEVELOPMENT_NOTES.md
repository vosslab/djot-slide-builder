# Lecture 07 development notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.


## `lect07b-allostery.djot`

Import record: `assets/lect07b-allostery/import_report.json`: 44 slides, no hidden slides. Ordinal 12 slot 1: `image_004.png` ->
`committed_pathway.drawn.svg`; ordinal 17 slot 1: `image_005.png` -> `feedback_inhibition.drawn.svg`; ordinals 39 and
40 slot 1: `image_017.jpg` -> `sequential_binding.drawn.svg`; ordinal 40 slot 2: `image_018.jpg` ->
`sequential_states.drawn.svg`. Preserve the A-F/e1-e5 pathway and F feedback to e1. The sequential
recipe retains the K1-K4 labels, relative arrow lengths, and binding orders. The blue subunit
contours show the T-like to R-like shape changes. A smaller green S marker indicates each occupied
subunit, including at full occupancy. Remaining original examples, plots, and mechanisms remain
useful to their specific teaching points.

## `lect07c-hemoglobin.djot`

Import record: `assets/lect07c-hemoglobin/import_report.json`: 64 slides, no hidden slides. No image slots changed; original molecular and
quantitative figures remain for their specific structural and binding evidence.

## `lect07xd-irrev_inhib.djot`

Import record: `assets/lect07xd-irrev_inhib/import_report.json`: 25 slides, no hidden slides. Ordinals 6, 10, 16, and 23 slot 1:
`image_002.png`, `image_005.png`, `image_009.png`, and `image_017.png` respectively
-> same basenames with `.drawn.svg`. Renewed generic modification, ubiquitin chain, cAMP/PKA
state, and phosphorylation summary preserve the lecture's labels and mechanism. The modification
recipe retains the full modifier and nucleotide outlines, places the four-unit chain count beside
the last ubiquitin, and fits the four-cAMP binding step between the PKA states. The PKA drawing
matches lecture 12B's pocket positions and subunit counts: two cAMP sites on each R subunit, with
the R pair together and both C subunits released.

## `lect07xe-ligand_binding.djot`

Import record: `assets/lect07xe-ligand_binding/import_report.json`: 28 slides, no hidden slides.
`image_001.jpg` and its quantitative ligand-binding plot remain linked; affinity equations, plots,
and drug examples are retained as the deck's evidence and applications. Slide 23's reaction image
replacement is documented below.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/allostery"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.allostery.build --output-dir "$out")
```

```sh
out="$PWD/_temp/modification"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.modification.build --output-dir "$out")
```

### Refresh the ubiquitin linkage

The toolkit's modification recipe embeds `ubiquitin_isopeptide.svg` in slide 10's
`image_005.drawn.svg`. Refresh that component separately after editing
`ubiquitin_isopeptide.cdml`. Its capped fragment `CCCCCNC(=O)C` keeps the four lysine
side-chain methylenes and the isopeptide amide. The left terminal carbon is covered by the
substrate and the right terminal carbon by the first ubiquitin.

From the slide-builder root, use the existing Ferrum helper to validate the CDML, render its
skeletal geometry, and crop the native SVG to the ink with padding. The scratch recipe then
embeds the refreshed component for review.

```sh
recipe="$HOME/nsh/svg-creative-tools/illustrations/biochem/modification"
mkdir -p _temp &&
out="$(mktemp -d "$PWD/_temp/ubiquitin.XXXXXX")" &&
source source_me.sh && python3 -c '
import pathlib
import sys
from lxml import etree
from biol301.chemistry import ferrum

recipe, out = map(pathlib.Path, sys.argv[1:])
name = "ubiquitin_isopeptide.svg"
parser = etree.XMLParser(remove_blank_text=True)
cdml = etree.parse(recipe / "ubiquitin_isopeptide.cdml", parser).getroot()
native = ferrum.render(etree.tostring(cdml, encoding="unicode"), skeletal=True)
svg = etree.fromstring(native.encode())
metadata = etree.parse(recipe / name).find("{http://www.w3.org/2000/svg}metadata")
metadata.tail = None
svg.insert(0, metadata)
(out / name).write_bytes(etree.tostring(svg, encoding="ASCII", pretty_print=True))
' "$recipe" "$out" &&
cp "$recipe/build.py" "$out/build.py" &&
(cd ~/nsh/svg-creative-tools && source source_me.sh &&
 python3 "$out/build.py" --output-dir "$out/rebuilt") &&
rsvg-convert --width 274 --background-color white --output "$out/preview.png" \
  "$out/rebuilt/image_005.drawn.svg"
```

Check that both endpoints tuck under their protein shapes, the carbonyl and amide are clear,
and the leaders still point to the correct features. If the crop shifts these features,
adjust the SVG placement and leaders in `build.py`. If the Ferrum version or source changes,
update the component's SVG metadata. Install the reviewed component beside the toolkit recipe
and the rebuilt `image_005.drawn.svg` in `assets/lect07xd-irrev_inhib/`.

## `lect07xe-ligand_binding.djot`

Deck slide 23 replaces `image_019.png` with the shared `image_019.drawn.svg`
Michaelis-Menten initial-rate scheme E + S &#x21CC; ES &#x2192; E + P. The product arrow shows the
k&#x2082; step used at low initial product concentration. Slides 20-21 retain their original
equation artwork as separate examples. See `../../../output/biochem_reactions.tsv`.
