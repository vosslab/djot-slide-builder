# Lecture 19 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect19b-genes.djot](lect19b-genes.djot)

The deck's cover crosswalk lists OpenStax *Biology 2e* sections 14.3-14.5 and 15.1-15.5. Sections 14.3-14.5 are prior DNA-replication context; the gene-to-protein and transcription material here chiefly connects to 15.1-15.3. The broader 15.1-15.5 range is a course sequence, not a claim that this deck teaches every section in equal depth.

"Infer the Block from Rescue" gives 2 minutes for an individual response and 2 minutes for partner comparison or solo revision, followed immediately by feedback. It adapts the ordered-pathway rescue pattern in `problems/molecular_biology-problems/beadle_tatum-metabolic_pathway.py` from the Biology Problems project. The slide credits Neil R. Voss, Biology Problems (CC BY 4.0). The matching practice transfer is [19B - Trace a pigment pathway block](../../practice/UNIT_3_STUDENT.md#19b---trace-a-pigment-pathway-block); its teaching key is [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md#19b---trace-a-pigment-pathway-block).

The active figures on source slides 6-22, 29, 32-33, 35-36, 38, 41-42, 45-49, and 51 are
original course diagrams replacing the recovered raster figures. They cover the flower cross,
pathway overview and rescue sequence, gene organization, central-dogma examples, and prokaryotic
and eukaryotic expression. They are not OpenStax or Pearson figures; no external figure is copied
or embedded, and no third-party license is claimed. Retained archival image files are not active
placements. The old Pearson credits were removed only where the corresponding figures were
replaced. The rescue table, teaching sequence, OpenStax reading citation, and Biology Problems
attribution remain as described above.

## [lect19c-rna_transcription.djot](lect19c-rna_transcription.djot)

OpenStax *Biology 2e* sections 15.2, "Prokaryotic Transcription," and 15.3, "Eukaryotic Transcription," support transcription, strand polarity, polymerases, and termination. The slide table gives the main roles of eukaryotic RNA polymerases I, II, and III. Additional examples in the speaker notes are optional detail, not required slide content. These sections do not serve as sources for the later RNA-processing lesson.

"Practice: Follow Strand Polarity" takes 5 minutes: 2 individual, 2 partner comparison, and 1 revision. Students identify the template and write RNA 5' to 3'; immediate feedback explains antiparallel reading and U-for-T. The prompt adapts the transcription pattern in `problems/molecular_biology-problems/rna_transcribe.py` and `rna_transcribe_lib.py` from Biology Problems, with visible Neil R. Voss, Biology Problems (CC BY 4.0) credit. The matching transfer is [19C - Identify the transcription template](../../practice/UNIT_3_STUDENT.md#19c---identify-the-transcription-template), with [instructor feedback](../../practice/UNIT_3_KEY.md#19c---identify-the-transcription-template).

Slide 27 keeps the three stages of transcription and adds a brief diagram prediction before the following orientation figure: students sketch the start point and transcription arrow, then compare with the diagram. The expected reasoning is that the promoter is upstream, the lower template strand is read 3' to 5' toward the right, and RNA is synthesized 5' to 3' in that direction.

The active figures on source slides 4-22, 28-33, 35-48, 51, and 53-55 are original BIOL 301
concept diagrams, not copied or adapted OpenStax or Pearson figures. The local recipes in
`~/nsh/svg-creative-tools/illustrations/biol301/` generate the promoter-map, transcription
initiation and stage, RNA-product, and RNA-release diagrams used in this deck. OpenStax
*Biology 2e* sections 15.2 and 15.3 support the scientific concepts. The on-slide OpenStax
citations identify the reading and its CC BY-NC-SA 4.0 terms; that license, including its
noncommercial condition, applies to OpenStax material and does not license the separately made
course diagrams.

The locally rendered structures on slides 23, 47, and 55 use deposited coordinates from RCSB PDB
entries [7MKO](https://www.rcsb.org/structure/7MKO),
[6CA0](https://www.rcsb.org/structure/6CA0), and [5FLM](https://www.rcsb.org/structure/5FLM).
Deposited coordinates are CC0 1.0 under the [wwPDB usage policy](https://www.rcsb.org/pages/usage-policy).
These are BIOL 301 course renders made with Goodsell Oxillustrate; the renderer's software
license is not the license for the output. The slide credits identify each accession,
coordinate-data status, and renderer. They do not claim that the generated image itself is
CC BY 4.0.

Slides 57-60 have separate image sources. On slide 57, the death-cap photograph is Eli
Madmartigan's [Wikimedia Commons image](https://commons.wikimedia.org/wiki/File:Amanita_phalloides_95057837.jpg),
CC0 1.0, resized and re-encoded with location metadata removed. The alpha-amanitin illustration
is local BIOL 301 course artwork drawn from the isomeric compound record
[PubChem CID 9543442](https://pubchem.ncbi.nlm.nih.gov/compound/9543442); it is not a copied PubChem
image. Slide 60's rifampicin illustration is likewise local BIOL 301 course artwork drawn from
[PubChem CID 135398735](https://pubchem.ncbi.nlm.nih.gov/compound/135398735), not a copied PubChem
image. PubChem records are data sources for these authored drawings, not image-license claims.
Slides 58 and 59 are local BIOL 301 course renderings of yeast Pol II-alpha-amanitin coordinates
from PDB [1K83](https://www.rcsb.org/structure/1K83); slide 60 is a local course rendering of
bacterial RNAP-rifampicin coordinates from PDB [1I6V](https://www.rcsb.org/structure/1I6V).
Both deposited coordinate sets are CC0 1.0 under the wwPDB policy. The local evidence in
`_temp/biol301_refresh/public/full/19Clate/notes.md` identifies these authored drawings and
coordinate views. `_temp/biol301_refresh/public/full/19C/integrate_art.py` maps the named local
source art into the lecture, and `sources.tsv` records each source and change. The slide 58
active PNG is 728 by 506 pixels; its staged 1137 by 1137 source is documented in that mapping
but is not byte-identical, so no byte-identity claim is made for that asset. The PDB and PubChem
records and the cited structure papers support the scientific concepts; those concept sources
are separate from image authorship and license statements. These are simplified structure views
and do not show detailed binding chemistry. The OpenStax CC BY-NC-SA 4.0 notice identifies the
cited reading; it is not the license for these separate figures. No individual creator byline
is asserted.


## April 6 course-design pass

Slide numbers above describe the art-integration source order. Find live items by heading.

- **19B, Where Is the Block?** An editable display of the historical *Neurospora* rescue pattern
  replaces the staged matrix as the first live task. The compact interpretation assumes a linear
  path and one blocked interval per class. The historical arginine evidence comes from
  [Srb and Horowitz (1944)](https://authors.library.caltech.edu/records/p0r1d-b3g19), building on
  Beadle and Tatum. Multiple genes and reactions can fall within one landmark interval.
  The complete course rescue image and pathway illustrations remain live or in Study Reference.
  The BPQ problem and rationale remain in the teaching route with 2 minutes each for private
  work and comparison or solo revision.
- **19C, Practice: Follow Strand Polarity** retains the original rightward problem, credit,
  five-minute response cycle, and immediate answer. **Now Polymerase Moves Left** reverses travel
  on the same displayed duplex. Students place the growing 3-prime end and read the new RNA from
  its 5-prime end. The continuing promoter and transcription-stage pictures keep the sequence in
  view. The 6CA0, 7MKO, 5FLM, 1K83, 1I6V and compound images retain separate course and source-data
  credits in Study Reference. Compact clickable credits preserve attribution, authorship,
  accessions, and coordinate status. No art bytes or rights classifications changed.
