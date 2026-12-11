# BIOL 301 writing assignment decks

Build the series from the repository root with `./build_slides.sh biol301/WRITING_ASSIGN/djot`.
The editable presentations are in `output/odp/` and the classroom PDFs are in `output/pdf/`.
The sequence uses `writing_assignment-2024.odt` for W1-W6.
Add the current term's dates, points, and assignment links before class.
The filenames use the assignment label alone, with two digits so W09 sorts before W10.
Local builds read the original visuals from ignored JPEG and PNG files in `assets/`.
Use section and subsection dividers at topic or activity changes. About six slides is a
reference for the median gap, and more frequent dividers are welcome.

| Deck | Source material and editorial choices |
| --- | --- |
| [writing_intro_create_method.djot](writing_intro_create_method.djot) | `CREATE_METHOD.pptx`, `awrite02b-writing_assign.odp`, and [Hoskins, Stevens, and Nehm (2007)](https://doi.org/10.1534/genetics.107.071183). The first-pass and reading slides draw on `discuss01b-create_method.odp` and `lect01b-create_method.odp`. The deck follows the five CREATE moves and W1–W6. The general course introduction stays in the original `discuss01-intro_create.odp`. |
| [writing_intro_parts_of_a_research_paper.djot](writing_intro_parts_of_a_research_paper.djot) | `awrite03b-research_papers.odp`, slides 2-20, supplies the original Jorge Cham PNGs. Figure-reading conventions draw on `discuss02-research_paper.odp` and `lect03c-research_papers.odp`. The evidence-tracing task uses Figure 2a from [Huang et al. (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10859913/). |
| [writing_w01_w03_concept_maps.djot](writing_w01_w03_concept_maps.djot) | `awrite02b-W1-concept_maps.odp` and `writing_assign1-abstracts_2024.odt`. The self-check draws on `w1_scoring.ods` and `w3_scoring.ods`. The short seedling abstract is a practice example. Assign the current W1 abstract separately. |
| [writing_w02_find_a_paper.djot](writing_w02_find_a_paper.djot) | `awrite05b-W2-find_a_research_paper.odp` and the 2024 handout give the selection criteria. `lecture02a-science_paper_2.odp`, `lect05c-science_paper.odp`, and `review_article.pdf` inform the article-type and DOI slides. Uses [Huang et al. (2023)](https://pubmed.ncbi.nlm.nih.gov/37106062/) from the 2024 abstract packet. Confirm the archived five-page minimum and review-article deduction before applying them. See the science communication readings below for the screening activities. |
| [writing_w04_draw_experiments.djot](writing_w04_draw_experiments.djot) | `awrite11c-W4-drawings.odp` shows how to work back from a figure to the experiment. The calibration example comes from `lab03-sample_results.pdf`. |
| [writing_w05_interpret_data.djot](writing_w05_interpret_data.djot) | `w5-writing_assign_5_template-hoskins_figure_s1.pdf` supplies the interpretation questions. `lab03-sample_results.pdf`, Table 2, supplies the absorbance and concentration example. Provide the current course worksheet separately. |
| [writing_w06_next_experiment.djot](writing_w06_next_experiment.djot) | The requirements come from W6 in the 2024 handout. The example follows up on the seedling experiment in W4 and W5. |
| [writing_lab_write_your_own_paper.djot](writing_lab_write_your_own_paper.djot) | `lab_report_guide.pdf`, `lab_report_checklist.pdf`, `how_to_write-results.pdf`, and `rubric-full_lab_report.pdf` guide the report structure. `GAPDH_lab_report_requirements.pdf` supplies the multi-week reporting example. The worked result uses the 32-fold dilution from `lab03-sample_results.pdf`, Table 2. The peer-review activity adapts `rubric-student_results_only.pdf`. See the science communication readings below for the writing models and revision activities. |
| [writing_w09_data_visualization.djot](writing_w09_data_visualization.djot) | Peter Tennant and Per Engzell's Advent Calendar examples on [scale](https://bsky.app/profile/pwgtennant.bsky.social/post/3n3w55ufotk26) and [error bars](https://bsky.app/profile/pwgtennant.bsky.social/post/3n3qwtxgwbc2z). The local Markdown copies of _Storytelling with Data_, _Learning Data Science_, and _The Visual Display of Quantitative Information_ inform the figure choices. The germination counts and shoot lengths are simulated for this deck. |
| [writing_w10_paper_retractions.djot](writing_w10_paper_retractions.djot) | [Blacklight's random-number report](https://blacklight.science/posts/papers-report-rng-data/) introduces a possible data problem. The [Retraction Watch Database guide](https://retractionwatch.com/retraction-watch-database-user-guide/) and its [reporting on the S&#233;ralini republication](https://retractionwatch.com/2014/06/24/retracted-seralini-gmo-rat-study-republished/) guide the status lookup. Biotech Lecture 12 Set 7 supplies the STAP and S&#233;ralini cases. The publisher notices and later studies support claims about each case. |

## Original classroom visuals

The JPEG and PNG copies stay local. Repeated images can share one file. The legacy metafiles
and one GIF were converted to PNG.

| Deck | Visual sources |
| --- | --- |
| CREATE and W1/W3 | The original map from `CREATE_METHOD.pptx` prompts students to explain what the links between terms mean. The W1/W3 deck uses additional concept-map examples from the earlier CREATE and concept-mapping lessons. |
| Research-paper sections and W2 | `awrite03b-research_papers.odp`, `awrite05b-W2-find_a_research_paper.odp`, and the `discuss02*`, `lect03c`, `lect05c`, `lect06b`, `lect16b`, and `lecture02a` research-paper presentations. Examples include the PHD Comics panels, article headers, figure and caption examples, citation tables, and original search screenshots. |
| W4-W6 | `awrite11c-W4-drawings.odp`, `write11c-writing_assign_4.odp`, `lect11b-writing_assign_4.odp`, `lect12b-writing_assign_4.odp`, the Hoskins worksheet PDF, and `Combined_W4.5.6.docx`. Examples include student drawings, the scanning illustrations, and the original worksheet. |
| W8 | `lab_report_guide.odt`, the two Lab 3 sample Results documents, and supplied sample lab reports. Source figures include the original photos, plots, tables, and formulas. Sample graphs stored as drawing instructions in PDFs are cropped from the original pages. |
| W9 and W10 | The Advent Calendar JPEGs, the archived Pearson process diagram, the Blacklight PNG, and the STAP photograph from the instructor's Biotech ethics slides. W9 biology practice uses editable data tables. |

The randomized bean seedling example is simulated. Each light condition has six seedlings.
Shoot lengths in centimeters are `3, 4, 4, 4, 4, 5` in light and `6, 7, 7, 7, 7, 8` in darkness.
The field observation in W5 is a separate simulated example. The W6 dry-mass experiment is a proposal.

The Lab 3 example carries over one archived reading. The estimate of 16.0 mg/mL comes from
499.3 &micro;g/mL multiplied by 32 and converted to mg/mL. It represents that dilution.
Use the current lab's criteria to decide which readings support the final result.

## Science communication readings

The books are in `~/MARKDOWN_BOOKS/science_communication/`. The seedling examples,
prompts, and model prose were written for the course.

W2 uses Lebrun's _Scientific Writing: A Reader and Writer's Guide_ (2007), chs. 5
and 11-12, to screen abstracts and headings and record questions during a first pass.
Zeiger's _Essentials of Writing Biomedical Research Papers_, 2nd ed. (2000), chs. 9-10,
informs the practice of tracing references to primary papers and identifying the main result.
The first slide after the W2 cover asks “What are the parts of a research paper?” Give students
time to answer from memory before showing the list or sharing the sample paper. The recall and
answer sequence comes from slides 2–3 of `awrite05b-W2-find_a_research_paper.odp`.

| Reading | Application in the lab-paper deck |
| --- | --- |
| Mimi Zeiger, _Essentials of Writing Biomedical Research Papers_, 2nd ed. (2000), chs. 2-4 and 6-8 | Build a measurable question, write comparisons and Results paragraphs, explain limitations, and make figure legends readable on their own. |
| Jennifer Peat, Elizabeth Elliott, Louise Baur, and Victoria Keena, _Scientific Writing: Easy When You Know How_ (2002), ch. 3 | Match each reported measurement and summary with the method used to obtain it. |
| James G. Paradis and Muriel L. Zimmerman, _The MIT Guide to Science and Engineering Communication_, 2nd ed. (2002), chs. 4-5 | Outline the claim and evidence before drafting, then check paragraph order before editing sentences. |
| Jean-Luc Lebrun, _Scientific Writing: A Reader and Writer's Guide_ (2007), ch. 11 | Write a standalone abstract that gives the question, approach, result, and conclusion. |

The original presentations and assignment handouts remain alongside the Djot folder.
