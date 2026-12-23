# Lecture 19 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect19b-genes.djot](lect19b-genes.djot)

The deck's cover crosswalk lists OpenStax *Biology 2e* sections 14.3-14.5 and 15.1-15.5. Sections 14.3-14.5 are prior DNA-replication context; the gene-to-protein and transcription material here chiefly connects to 15.1-15.3. The broader 15.1-15.5 range is a course sequence, not a claim that this deck teaches every section in equal depth.

"Infer the Block from Rescue" gives 2 minutes for an individual response and 2 minutes for partner comparison or solo revision, followed immediately by feedback. It adapts the ordered-pathway rescue pattern in `problems/molecular_biology-problems/beadle_tatum-metabolic_pathway.py` from the Biology Problems project. The slide credits Neil R. Voss, Biology Problems (CC BY 4.0). The matching practice transfer is [19B - Trace a pigment pathway block](../../practice/UNIT_3_STUDENT.md#19b---trace-a-pigment-pathway-block); its teaching key is [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md#19b---trace-a-pigment-pathway-block).

Recovered components from the Spring 2024 source PDF
(`../../old/Current-Unit_3-Spring_2024/lect19b-genes.pdf`) restore artwork and positioned labels at
source pages 4, 7-16, 30, 36, and 43-44. Each component stays in its original sequence; the source
page 30 had no visible credit, so none was added. The bacterial transcription, bacterial
transcription/translation, and eukaryotic transcription figures come from source pages 40-42 and
retain their visible 2008 Pearson credit. The PDF does not establish a reuse license for the
archival or Pearson artwork; classroom use and local handling follow
[CLASSROOM_SLIDE_FAIR_USE.md](../../../docs/CLASSROOM_SLIDE_FAIR_USE.md).

## [lect19c-rna_transcription.djot](lect19c-rna_transcription.djot)

OpenStax *Biology 2e* sections 15.2, "Prokaryotic Transcription," and 15.3, "Eukaryotic Transcription," support transcription, strand polarity, polymerases, and termination. The slide table gives the main roles of eukaryotic RNA polymerases I, II, and III. Additional examples in the speaker notes are optional detail, not required slide content. These sections do not serve as sources for the later RNA-processing lesson.

"Practice: Follow Strand Polarity" takes 5 minutes: 2 individual, 2 partner comparison, and 1 revision. Students identify the template and write RNA 5' to 3'; immediate feedback explains antiparallel reading and U-for-T. The prompt adapts the transcription pattern in `problems/molecular_biology-problems/rna_transcribe.py` and `rna_transcribe_lib.py` from Biology Problems, with visible Neil R. Voss, Biology Problems (CC BY 4.0) credit. The matching transfer is [19C - Identify the transcription template](../../practice/UNIT_3_STUDENT.md#19c---identify-the-transcription-template), with [instructor feedback](../../practice/UNIT_3_KEY.md#19c---identify-the-transcription-template).

Slide 27 keeps the three stages of transcription and adds a brief diagram prediction before the following orientation figure: students sketch the start point and transcription arrow, then compare with the diagram. The expected reasoning is that the promoter is upstream, the lower template strand is read 3' to 5' toward the right, and RNA is synthesized 5' to 3' in that direction.

Single-figure components were recovered from the Spring 2024 source PDF
(`../../old/Current-Unit_3-Spring_2024/lect19c-rna_transcription.pdf`), pages 25-27, 31, 44, and 47,
corresponding to Campbell figures 17.7-2, 17.7-3, 17.7-4, the 17.7a build, 17.8, and a later 17.7a
build. Each visible figure retains its Pearson credit. The recovered figures are legacy course
artwork, not OpenStax figures; the source PDF supplies no reuse license. Other original raster
figures remain in their source positions. Keep classroom copies local under the course's
[fair-use guidance](../../../docs/CLASSROOM_SLIDE_FAIR_USE.md).

The source PDF page 24 (figure 17.7-1) has the promoter, transcription unit, polymerase, start point, and strand-direction labels but only the initial DNA state. The imported slide 28 image retained the DNA and polymerase artwork while omitting those labels. To repair it, `figure_promoter.svg` uses the matching top state and labels from the existing `figure_initiation.svg` component recovered from page 25 (figure 17.7-2); it is a viewBox crop of that component, not a new extraction from page 24 or a new figure. A white mask removes the page-25 initiation marker and transition arrow below the crop; visible credit remains on slide 28. The crop was checked against page 24 for matching label and strand orientation. The viewBoxes for `figure_initiation.svg` and `figure_elongation.svg` were tightened to their complete artwork to reduce empty margins; the termination component already uses its available height, so its viewBox is unchanged.
