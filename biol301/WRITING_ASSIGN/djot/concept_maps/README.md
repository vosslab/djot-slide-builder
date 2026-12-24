# BIOL 301 concept map examples

Practice reading concept maps for Writing Assignments 1 and 3 with these worked examples from
the course archive. These historical examples use archived course passages. For your current
W1 assignment, choose one of the supplied abstracts. In W3, use the abstract of your approved
W2 paper. Follow the current assignment instructions for your own submission.
The 2017-2 worked map uses a passage from the article discussion.

## Try a worked example

1. Open a course passage in the table and download its CSV.
2. Open [Concept Map Maker](https://vosslab.github.io/concept-map-maker/). Choose **Start blank**,
   then **Import triples CSV**.
3. Find the main concept, pick a branch, and read each arrow aloud as a sentence. Point to the
   part of the course passage that backs it up.
4. Use the ten definitions beside each example to review unfamiliar terms.

The course archive also includes the [Spring 2024 W1 guidelines](../../old/abstracts/W1_GUIDELINES_2024.md).

## Choosing vocabulary

Pick ten technical words, abbreviations, or short phrases from the course passage that another
BIOL 301 student would probably need to look up. Define each in your own words. Use arrows on the
map to explain how the study's concepts fit together.

## Rebuilding the examples

From the Djot repository root, run:

```bash
source source_me.sh && python3 deck_tools.py concept-maps --format both
```

Open `output/concept_maps/index.html` and share the entire `output/concept_maps/` folder.
The gallery includes PDF and SVG maps, CSV downloads, and vocabulary for offline use. Give
students the course passages separately for the reading activity. See
[docs/USAGE.md](../../../../docs/USAGE.md#rebuild-biol-301-concept-maps) for format options.

For these worked examples, start with one main concept and make every bubble reachable
by following the arrows. Give each pair of concepts one arrow. If two verbs connect
the same bubbles, read both sentences and keep the one that explains the finding.
If they describe different treatments, give each treatment its own branch.

Review three-arrow loops and long chains against the course passage. Keep the sequence when
the order matters. The depth counts help spot a branch that could start closer to the
main concept. These checks apply to the worked examples.

## Worked maps

| Year | Selection | Course passage | Bubbles | Concept Map Maker | Vocabulary |
| --- | --- | --- | ---: | --- | --- |
| 2010 | 1 | [Ang2 inhibition in colon-cancer tumors](../../old/abstracts/W1_ABSTRACTS_2010.md#abstract) | 31 | [CSV](maps/w1_2010_1.csv) | [Ten definitions](GLOSSARIES.md#2010-1-ang2-inhibition-in-colon-cancer-tumors) |
| 2011 | 1 | [Predicting mRNA translation rates](../../old/abstracts/W1_ABSTRACTS_2011.md#abstract-1) | 30 | [CSV](maps/w1_2011_1.csv) | [Ten definitions](GLOSSARIES.md#2011-1-predicting-mrna-translation-rates) |
| 2011 | 2 | [How kinesin 13 depolymerizes microtubules](../../old/abstracts/W1_ABSTRACTS_2011.md#abstract-2) | 30 | [CSV](maps/w1_2011_2.csv) | [Ten definitions](GLOSSARIES.md#2011-2-how-kinesin-13-depolymerizes-microtubules) |
| 2012 | 1 | [How precursor structure shapes miRNA processing](../../old/abstracts/W1_ABSTRACTS_2012.md#abstract-1) | 32 | [CSV](maps/w1_2012_1.csv) | [Ten definitions](GLOSSARIES.md#2012-1-how-precursor-structure-shapes-mirna-processing) |
| 2013 | 1 | [CRISPR surveillance by Cascade](../../old/abstracts/W1_ABSTRACTS_2013.md#abstract-1) | 31 | [CSV](maps/w1_2013_1.csv) | [Ten definitions](GLOSSARIES.md#2013-1-crispr-surveillance-by-cascade) |
| 2013 | 2 | [The eukaryotic 60S ribosomal subunit](../../old/abstracts/W1_ABSTRACTS_2013.md#abstract-2) | 30 | [CSV](maps/w1_2013_2.csv) | [Ten definitions](GLOSSARIES.md#2013-2-the-eukaryotic-60s-ribosomal-subunit) |
| 2014/2015 | 1 | [Yar1 guides rpS3 during ribosome assembly](../../old/abstracts/W1_ABSTRACTS_2014_2015.md#abstract-1) | 30 | [CSV](maps/w1_2014_2015_1.csv) | [Ten definitions](GLOSSARIES.md#2014-2015-1-yar1-guides-rps3-during-ribosome-assembly) |
| 2014/2015 | 2 | [Coiled-coil proteins in insect silk](../../old/abstracts/W1_ABSTRACTS_2014_2015.md#abstract-2) | 37 | [CSV](maps/w1_2014_2015_2.csv) | [Ten definitions](GLOSSARIES.md#2014-2015-2-coiled-coil-proteins-in-insect-silk) |
| 2016 | 1 | [Malaria parasite remodeling an infected red blood cell](../../old/abstracts/W1_ABSTRACTS_2016.md#abstract-1) | 32 | [CSV](maps/w1_2016_1.csv) | [Ten definitions](GLOSSARIES.md#2016-1-malaria-parasite-remodeling-an-infected-red-blood-cell) |
| 2016 | 2 | [Conserved ribosomal RNA elements across life](../../old/abstracts/W1_ABSTRACTS_2016.md#abstract-2) | 34 | [CSV](maps/w1_2016_2.csv) | [Ten definitions](GLOSSARIES.md#2016-2-conserved-ribosomal-rna-elements-across-life) |
| 2017 | 1 | [Nuclear genome transfer and inherited mitochondrial disorders](../../old/abstracts/W1_ABSTRACTS_2017.md#abstract-1) | 32 | [CSV](maps/w1_2017_1.csv) | [Ten definitions](GLOSSARIES.md#2017-1-nuclear-genome-transfer-and-inherited-mitochondrial-disorders) |
| 2017 | 2 | [Proposed limits on human lifespan](../../old/abstracts/W1_ABSTRACTS_2017.md#abstract-2) | 30 | [CSV](maps/w1_2017_2.csv) | [Ten definitions](GLOSSARIES.md#2017-2-proposed-limits-on-human-lifespan) |
| 2019 | 1 | [Diprovocim cancer-immunotherapy study](../../old/abstracts/W1_ABSTRACTS_2019.md#abstract-1) | 33 | [CSV](maps/w1_2019_1.csv) | [Ten definitions](GLOSSARIES.md#2019-1-diprovocim-cancer-immunotherapy-study) |
| 2019 | 2 | [Prenatal Tdap and ASD cohort study](../../old/abstracts/W1_ABSTRACTS_2019.md#abstract-2) | 33 | [CSV](maps/w1_2019_2.csv) | [Ten definitions](GLOSSARIES.md#2019-2-prenatal-tdap-and-asd-cohort-study) |
| 2020 | 1 | [Tomato pan-genome and flavor](../../old/abstracts/W1_ABSTRACTS_2020.md#abstract-1) | 32 | [CSV](maps/w1_2020_1.csv) | [Ten definitions](GLOSSARIES.md#2020-1-tomato-pan-genome-and-flavor) |
| 2020 | 2 | [Inherited pain insensitivity](../../old/abstracts/W1_ABSTRACTS_2020.md#abstract-2) | 38 | [CSV](maps/w1_2020_2.csv) | [Ten definitions](GLOSSARIES.md#2020-2-inherited-pain-insensitivity) |
| 2021 | 1 | [Broad influenza immune response](../../old/abstracts/W1_ABSTRACTS_2021.md#abstract-1) | 38 | [CSV](maps/w1_2021_1.csv) | [Ten definitions](GLOSSARIES.md#2021-1-broad-influenza-immune-response) |
| 2021 | 2 | [Gene editing and tumor outcomes](../../old/abstracts/W1_ABSTRACTS_2021.md#abstract-2) | 30 | [CSV](maps/w1_2021_2.csv) | [Ten definitions](GLOSSARIES.md#2021-2-gene-editing-and-tumor-outcomes) |
| 2022 | 1 | [mRNA-based cancer therapeutics](../../old/abstracts/W1_ABSTRACTS_2022.md#abstract-1) | 32 | [CSV](maps/w1_2022_1.csv) | [Ten definitions](GLOSSARIES.md#2022-1-mrna-based-cancer-therapeutics) |
| 2022 | 2 | [Cultured bovine muscle tissue](../../old/abstracts/W1_ABSTRACTS_2022.md#abstract-2) | 30 | [CSV](maps/w1_2022_2.csv) | [Ten definitions](GLOSSARIES.md#2022-2-cultured-bovine-muscle-tissue) |
| 2023 | 2 | [Blood markers and clinical Alzheimer's disease risk](../../old/abstracts/W1_ABSTRACTS_2023.md#abstract-2) | 30 | [CSV](maps/w1_2023_2.csv) | [Ten definitions](GLOSSARIES.md#2023-2-blood-markers-and-clinical-alzheimers-disease-risk) |
| 2024 | 1 | [mRNA nanoparticles in a peanut-allergy model](../../old/abstracts/W1_ABSTRACTS_2024.md#abstract-1) | 31 | [CSV](maps/w1_2024_1.csv) | [Ten definitions](GLOSSARIES.md#2024-1-mrna-nanoparticles-in-a-peanut-allergy-model) |
| 2024 | 2 | [Stomach-derived insulin-secreting organoids](../../old/abstracts/W1_ABSTRACTS_2024.md#abstract-2) | 31 | [CSV](maps/w1_2024_2.csv) | [Ten definitions](GLOSSARIES.md#2024-2-stomach-derived-insulin-secreting-organoids) |
| Demo | &mdash; | [LNP-mRNA delivery for inherited retinal disease](../../old/abstracts/W1_ABSTRACT_DEMO.md#lipid-nanoparticle-delivery-systems-to-enable-mrna-based-therapeutics) | 30 | [CSV](maps/w1_demo.csv) | [Ten definitions](GLOSSARIES.md#demo-lnp-mrna-delivery-for-inherited-retinal-disease) |

## Archive entries without maps

- [2012, abstract 2](../../old/abstracts/W1_ABSTRACTS_2012.md#abstract-2). The general findings on non-enveloped virus entry support a short concept map. Reaching 30 bubbles would require redundant labels or more detail on experimental virology.
- [2018, abstract 1](../../old/abstracts/W1_ABSTRACTS_2018.md#abstract-1). The abstract's central findings concern engineering a replication-competent viral vector.
- [2018, abstract 2](../../old/abstracts/W1_ABSTRACTS_2018.md#abstract-2). The epidemiological findings alone support too few concepts for a full map.
- [2023, abstract 1](../../old/abstracts/W1_ABSTRACTS_2023.md#abstract-1). The abstract's central findings concern engineering cocaine biosynthesis.
